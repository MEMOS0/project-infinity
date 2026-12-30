"""Permanent learning metrics dashboard required by owner.
Tracks Brier/calibration, alpha vs BTC, drawdown, net expectancy, counterfactual PnL,
rule versioning, and validation coverage. Hypothesis counts are not treated as validated learning.
"""
import json, math, os, sys, time
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSBASE = os.path.join(BASE, '03_MARKET_INTELLIGENCE/timeseries')
OUT_JSON = os.path.join(BASE, '15_OPERATIONS/learning-metrics.json')
OUT_MD = os.path.join(BASE, '15_OPERATIONS/learning-metrics.md')
LOCK_PATH = os.path.join(BASE, '15_OPERATIONS/learning-metrics.lock')

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
    try:
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        sys.exit(0)
except Exception:
    pass


def jload(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except Exception:
        return default


def lines_jsonl(path):
    try:
        return [json.loads(x) for x in open(path, encoding='utf-8') if x.strip()]
    except Exception:
        return []


def max_drawdown(vals):
    peak = None
    worst = 0.0
    for v in vals:
        if peak is None or v > peak:
            peak = v
        if peak:
            worst = min(worst, v / peak - 1)
    return worst * 100


def close_notional(t):
    try:
        return float(t.get('qty') or 0) * float(t.get('entry') or t.get('px') or 0)
    except Exception:
        return 0.0


def compute():
    now = datetime.now(timezone.utc).isoformat()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from prediction_schema import canonicalize, reconcile
    preds = lines_jsonl(os.path.join(BASE, '12_PREDICTIONS/Active_Predictions/predictions.jsonl'))
    canon = [canonicalize(p) for p in preds]
    recon = reconcile(canon)
    # canonical scoring: ALL resolved outcomes count — hit/miss/scored-hit/scored-miss/resolved+verdict
    scored = [c for c in canon if c['outcome'] in ('hit', 'miss')]
    quarantined = [c for c in canon if c['status'] == 'quarantined']
    briers = []
    buckets = {}
    for p in scored:
        conf = p['confidence']
        out = 1.0 if p['outcome'] == 'hit' else 0.0
        briers.append((conf - out) ** 2)
        b = round(conf, 1)
        buckets.setdefault(b, []).append(out)
    calibration = []
    for b, vals in sorted(buckets.items()):
        calibration.append({
            'confidence_bucket': b,
            'n': len(vals),
            'empirical_hit_rate': round(sum(vals) / len(vals), 4),
            'calibration_gap': round((sum(vals) / len(vals)) - b, 4),
        })

    perf = lines_jsonl(os.path.join(TSBASE, 'portfolio-performance.jsonl'))
    latest_perf = perf[-1] if perf else {}
    pt1_series = [200.0] + [float(x['PT1']) for x in perf if x.get('PT1') is not None]
    alpha_usd = latest_perf.get('active_minus_btc')
    alpha_pct = (alpha_usd / 200 * 100) if alpha_usd is not None else None
    try:
        pt1_now = float(latest_perf.get('PT1')) if latest_perf.get('PT1') is not None else None
    except Exception:
        pt1_now = None
    alpha_vs_cash_usd = (pt1_now - 200.0) if pt1_now is not None else None
    naive_briers = [(0.5 - (1.0 if p['outcome'] == 'hit' else 0.0)) ** 2 for p in scored]
    naive_brier = round(sum(naive_briers) / len(naive_briers), 4) if naive_briers else None
    # Point-in-time-safe Brier Skill Score (v2 — temporal-leakage fixed):
    # A historical outcome may enter a reference pool ONLY if its market resolution time
    # is strictly before the candidate prediction's creation time. Records without a
    # known market resolution time NEVER enter reference pools. No creation-time substitution.
    # Fallback usage is counted and reported.
    created_sorted = sorted(
        [c for c in scored if c['_created_dt']],
        key=lambda c: c['_created_dt'])
    ref_sq = 0.0
    mine_sq = 0.0
    n_bss = 0
    fallback_counts = {'family-pool': 0, 'overall-pool': 0, 'constant-0.5': 0, 'unscorable-no-created-time': len(scored) - len(created_sorted)}
    bss_detail_notes = []
    for p in created_sorted:
        ct = p['_created_dt']
        fam = p.get('family')
        eligible = [h for h in scored
                    if h['_resolution_dt'] is not None and h['_resolution_dt'] < ct and h is not p]
        prior_fam = [h for h in eligible if fam and h.get('family') == fam]
        if len(prior_fam) >= 3:
            rate = sum(1.0 if h['outcome'] == 'hit' else 0.0 for h in prior_fam) / len(prior_fam)
            fallback_counts['family-pool'] += 1
        elif len(eligible) >= 3:
            rate = sum(1.0 if h['outcome'] == 'hit' else 0.0 for h in eligible) / len(eligible)
            fallback_counts['overall-pool'] += 1
        else:
            rate = 0.5
            fallback_counts['constant-0.5'] += 1
        out = 1.0 if p['outcome'] == 'hit' else 0.0
        conf = p['confidence']
        ref_sq += (rate - out) ** 2
        mine_sq += (conf - out) ** 2
        n_bss += 1
    if n_bss and ref_sq > 0:
        bss = round(1 - (mine_sq / ref_sq), 4)
    else:
        bss = None
    n_excluded_from_pools = sum(1 for c in scored if c['_resolution_dt'] is None)
    # binomial-style uncertainty on Brier: se of mean of squared errors
    if len(briers) >= 2:
        m = sum(briers) / len(briers)
        var = sum((x - m) ** 2 for x in briers) / (len(briers) - 1)
        brier_se = round((var / len(briers)) ** 0.5, 4)
    else:
        brier_se = None

    led = jload(os.path.join(BASE, '09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'), {})
    closes = [t for t in led.get('trades', []) if 'close' in str(t.get('action', ''))]
    pnls = [float(t.get('pnl') or 0) for t in closes]
    costs = [float(t.get('exit_cost') or 0) + float(t.get('entry_cost_alloc') or 0) for t in closes]
    notionals = [close_notional(t) for t in closes]
    # Cost accounting v2: count each entry fee once. Legacy TAO/NEAR positions have no
    # recorded open row, so their entry_cost_alloc must be counted at close; later positions
    # already have an open row with fees_usd, making entry_cost_alloc a duplicate attribution field.
    total_costs_all = 0.0
    open_syms = {t.get('sym') for t in led.get('trades', []) if t.get('action') == 'open'}
    for t in led.get('trades', []):
        total_costs_all += float(t.get('fees_usd') or 0) + float(t.get('exit_cost') or 0)
        if 'close' in str(t.get('action', '')) and t.get('sym') not in open_syms:
            total_costs_all += float(t.get('entry_cost_alloc') or 0)
    # Rolling-7d cost drag uses the same count-entry-once accounting.
    def row_ts(tr):
        try:
            return datetime.fromisoformat(str(tr.get('ts') or tr.get('opened_utc')).replace('Z','+00:00')).timestamp()
        except Exception:
            return 0
    now_ts = datetime.now(timezone.utc).timestamp()
    open_syms_week = {t.get('sym') for t in led.get('trades', []) if t.get('action') == 'open' and now_ts - row_ts(t) <= 7*86400}
    costs_7d = 0.0
    for t in led.get('trades', []):
        if now_ts - row_ts(t) <= 7*86400:
            costs_7d += float(t.get('fees_usd') or 0) + float(t.get('exit_cost') or 0)
            if 'close' in str(t.get('action', '')) and t.get('sym') not in open_syms_week:
                costs_7d += float(t.get('entry_cost_alloc') or 0)
    equity_now = latest_perf.get('PT1')

    cf_rows = jload(os.path.join(BASE, '10_DECISIONS/counterfactuals.json'), [])
    cf_usd = 0.0
    cf_known = 0
    cf_unknown = 0
    cf_details = []
    for r in cf_rows:
        latest = (r.get('checks') or {}).get('latest') or {}
        ret = latest.get('hold_ret_pct')
        if ret is None:
            continue
        match = None
        for t in closes:
            if t.get('sym') == r.get('sym') and r.get('exit_px') and t.get('px'):
                try:
                    if abs(float(t['px']) / float(r['exit_px']) - 1) < 0.002:
                        match = t
                        break
                except Exception:
                    pass
        if match:
            val = float(match.get('qty') or 0) * float(match.get('px') or 0)
            usd = val * ret / 100.0
            cf_usd += usd
            cf_known += 1
            cf_details.append({'sym': r.get('sym'), 'exit_px': r.get('exit_px'), 'hold_ret_pct': round(ret, 3), 'approx_counterfactual_usd': round(usd, 4), 'reason': r.get('reason')})
        else:
            cf_unknown += 1

    graveyard = jload(os.path.join(BASE, '02_RESEARCH/hypothesis-graveyard.json'), {'entries': []})
    mt_rows = jload(os.path.join(BASE, '02_RESEARCH/multiple-testing-funding-bh.json'), [])
    mt_passes = sum(1 for x in mt_rows if x.get('passes_q')) if isinstance(mt_rows, list) else 0
    # repointed Dec-30: regime-labels.jsonl orphaned (no producer); canonical feed is regime-state.jsonl
    regime_rows = lines_jsonl(os.path.join(TSBASE, 'regime-state.jsonl'))
    current_regime = regime_rows[-1] if regime_rows else {}
    regime_perf = jload(os.path.join(TSBASE, 'regime-performance.json'), {})

    rej_rows = lines_jsonl(os.path.join(BASE, '10_DECISIONS/rejected-opportunity-outcomes.jsonl'))
    rej_rets = [float(r.get('return_pct') or 0) for r in rej_rows if r.get('return_pct') is not None]
    rej_by_horizon = {}
    for h in sorted(set(str(r.get('horizon')) for r in rej_rows)):
        vals = [float(r.get('return_pct') or 0) for r in rej_rows if str(r.get('horizon')) == h and r.get('return_pct') is not None]
        if vals:
            rej_by_horizon[h] = {
                'n': len(vals),
                'mean_return_pct': round(sum(vals) / len(vals), 4),
                'protective_rate': round(sum(1 for v in vals if v < 0) / len(vals), 4),
                'note': 'negative forward return means rejection protected capital; positive means missed upside',
            }
    mfe_dash = jload(os.path.join(BASE, '15_OPERATIONS/mfe-mae-dashboard.json'), {})
    mfe_closed = mfe_dash.get('closed_summary', {})

    registry = jload(os.path.join(BASE, '02_RESEARCH/rule-registry.json'), {'rules': []})
    rules = registry.get('rules', []) if isinstance(registry, dict) else (registry if isinstance(registry, list) else [])
    active_rules = [r for r in rules if str(r.get('status', '')).startswith('active')]
    deprecated_rules = [r for r in rules if r.get('status') == 'deprecated']
    validation_ready = [r for r in rules if 'n=' in str(r.get('evidence', '')) or 'forward' in str(r.get('evidence', '')).lower()]

    out = {
        'ts': now,
        'prediction_metrics': {
            'open_predictions': recon['open'],
            'scored_predictions': len(scored),
            'brier_score': round(sum(briers) / len(briers), 4) if briers else None,
            'brier_score_se': brier_se,
            'naive_brier_05': naive_brier,
            'brier_skill_score_vs_baserate': bss,
            'bss_note': 'positive = skill beyond base-rate; negative = worse; point-in-time pools only (resolution time strictly before creation)',
            'bss_fallback_usage': fallback_counts,
            'bss_n': n_bss,
            'n_resolved_excluded_from_pools_no_market_time': n_excluded_from_pools,
            'brier_note': 'insufficient sample' if len(briers) < 10 else 'usable but still small',
            'confidence_calibration': calibration,
            'reconciliation': recon,
            'quarantined_ids': [c['id'] for c in quarantined],
            'schema_version': 'pred-schema-v1',
        },
        'portfolio_metrics': {
            'pt1_equity': equity_now,
            'btc_benchmark': latest_perf.get('PT2'),
            'alpha_vs_btc_usd': alpha_usd,
            'alpha_vs_btc_pct_of_initial': round(alpha_pct, 3) if alpha_pct is not None else None,
            'alpha_vs_cash_usd': round(alpha_vs_cash_usd, 4) if alpha_vs_cash_usd is not None else None,
            'pt1_max_drawdown_pct_since_inception': round(max_drawdown(pt1_series), 3) if pt1_series else None,
        },
        'execution_metrics': {
            'closed_trade_count': len(closes),
            'realized_net_pnl': round(sum(pnls), 4),
            'net_expectancy_per_closed_trade_usd': round(sum(pnls) / len(pnls), 4) if pnls else None,
            'net_expectancy_per_100_notional': round(100 * sum(pnls) / sum(notionals), 4) if sum(notionals) else None,
            'explicit_costs_closed_trades': round(sum(costs), 4),
            'explicit_costs_all_trade_actions': round(total_costs_all, 4),
            'cost_drag_pct_of_current_equity': round(100 * total_costs_all / equity_now, 4) if equity_now else None,
            'costs_rolling_7d': round(costs_7d, 4),
            'cost_drag_rolling_7d_pct_of_current_equity': round(100 * costs_7d / equity_now, 4) if equity_now else None,
        },
        'rejection_metrics': {
            'labeled_outcomes': len(rej_rows),
            'mean_forward_return_pct': round(sum(rej_rets) / len(rej_rets), 4) if rej_rets else None,
            'protective_rate': round(sum(1 for v in rej_rets if v < 0) / len(rej_rets), 4) if rej_rets else None,
            'by_horizon': rej_by_horizon,
            'note': 'protective means rejected asset fell after rejection; small sample and decision-type heterogeneous',
        },
        'mfe_mae_metrics': {
            'closed_n': mfe_closed.get('n'),
            'mfe_mean_pct': mfe_closed.get('mfe_mean_pct'),
            'mae_mean_pct': mfe_closed.get('mae_mean_pct'),
            'capture_ratio_mean': mfe_closed.get('capture_ratio_mean'),
            'optimization_status': mfe_dash.get('optimization_status'),
        },
        'counterfactual_metrics': {
            'approx_counterfactual_pnl_usd_if_held': round(cf_usd, 4),
            'matched_rows': cf_known,
            'unmatched_rows': cf_unknown,
            'note': 'positive means exits were costly so far; negative means exits protected capital',
            'details': cf_details,
        },
        'rule_versioning': {
            'registry_path': '02_RESEARCH/rule-registry.json',
            'total_rules': len(rules),
            'active_rules': len(active_rules),
            'deprecated_rules': len(deprecated_rules),
            'rules_with_any_validation_evidence': len(validation_ready),
            'out_of_sample_validated_rules': 0,
            'out_of_sample_note': 'no rule has completed enough forward validation yet; forward validation is mandatory before promotion',
            'rules': [{'id': r.get('id'), 'version': r.get('version'), 'status': r.get('status'), 'name': r.get('name')} for r in rules],
        },
        'validation_coverage': {
            'anti_overfitting_gate': 'active',
            'priced_in_catalyst_gate': 'active',
            'cost_drag_gate': 'active',
            'measurement_trust_standard': 'active',
            'hypothesis_graveyard_entries': len(graveyard.get('entries', [])),
            'multiple_testing': {
                'family': 'funding-asset-bucket-primary',
                'tests': len(mt_rows) if isinstance(mt_rows, list) else 0,
                'strict_bh_q10_passes': mt_passes,
                'note': 'no normal-size promotion unless batch correction passes or forward validation adds independent evidence',
            },
            'current_regime': {k: current_regime.get(k) for k in ('btc_trend', 'vol_state', 'dispersion_state', 'breadth_pos', 'btc_ret28d') if current_regime.get(k) is not None} or current_regime.get('regime'),
            'regime_performance': regime_perf.get('regimes', {}),
            'standard_path': '02_RESEARCH/validation-standards-v1.md',
        },
    }
    out['real_money_readiness'] = compute_gates(out)
    return out


def compute_gates(d):
    """Machine-readable real-money readiness gates (v1). Each gate exposes definition,
    measurement, effective n, evaluation time, and verdict PASS/FAIL/INSUFFICIENT_DATA.
    Passing research gates NEVER enables real-money trading — final verdict is always
    owner-decision. No timeline predictions."""
    now = datetime.now(timezone.utc).isoformat()
    evaluated = now
    gates = {}

    # GATE1: forward violence-reversal evidence — distinct prints measured at exact-time h8+
    try:
        rows = lines_jsonl(os.path.join(TSBASE, 'violence-print-outcomes.jsonl'))
        def norm_ct(x):
            return str(x or '').replace(' UTC', '').strip()
        byprint = {}
        for r in rows:
            key = (r.get('sym'), norm_ct(r.get('candle_time')))
            mh = r.get('mark_h') or 0
            if mh >= 8 and r.get('fwd_xs') is not None:
                cur = byprint.get(key)
                if cur is None or mh > cur[0]:
                    byprint[key] = (mh, float(r['fwd_xs']))
        # cluster-dependence adjustment: prints in the same asset within 24h are ONE regime
        # observation for independence purposes (per violence-clustering doctrine)
        from datetime import datetime as _dt
        def parse_ct(ct):
            try:
                return _dt.fromisoformat(ct.replace(' ', 'T')).timestamp()
            except Exception:
                return 0
        items = sorted(byprint.items(), key=lambda kv: parse_ct(kv[0][1]))
        clusters = []
        for key, val in items:
            sym, ct = key
            t = parse_ct(ct)
            placed = False
            for cl in clusters:
                if cl['sym'] == sym and abs(t - cl['last_t']) <= 86400:
                    cl['members'].append((key, val))
                    cl['last_t'] = t
                    placed = True
                    break
            if not placed:
                clusters.append({'sym': sym, 'last_t': t, 'members': [(key, val)]})
        # cluster outcome = mean of member outcomes
        cl_outcomes = []
        for cl in clusters:
            vals = [v[1] for _, v in cl['members']]
            cl_outcomes.append(sum(vals) / len(vals))
        n1 = len(byprint)
        n_eff = len(clusters)
        pos = sum(1 for v in byprint.values() if v[1] > 0)
        rate = round(pos / n1, 4) if n1 else None
        pos_cl = sum(1 for x in cl_outcomes if x > 0)
        rate_eff = round(pos_cl / n_eff, 4) if n_eff else None
        # verdict uses cluster-adjusted effective sample — raw count reported for transparency
        if n_eff < 10:
            v1 = 'INSUFFICIENT_DATA'
        else:
            v1 = 'PASS' if (rate_eff or 0) > 0.5 else 'FAIL'
        g1_meas = {'distinct_prints_measured_h8plus': n1, 'positive_xs_rate': rate,
                   'independent_clusters': n_eff, 'cluster_adjusted_positive_rate': rate_eff,
                   'note': 'verdict uses cluster-adjusted count: same-asset prints within 24h are one regime observation'}
    except Exception as e:
        v1, g1_meas = 'INSUFFICIENT_DATA', {'error': repr(e)}
    gates['GATE1_forward_edge_sample'] = {
        'definition': '10+ distinct violence prints with exact-time h8+ forward marks AND positive excess-return rate > 0.5',
        'measurement': g1_meas, 'effective_n': g1_meas.get('independent_clusters'),
        'verdict': v1, 'evaluated_at': evaluated,
        'reason': ('effective independent clusters too few' if v1 == 'INSUFFICIENT_DATA' else f"cluster-adjusted positive rate {g1_meas.get('cluster_adjusted_positive_rate')} vs required >0.5"),
    }

    # GATE2: PT14/PT15 beat BTC net-of-cost over >= 14 days
    try:
        pt14 = jload(os.path.join(BASE, '09_PORTFOLIOS/Paper_Trading/PT14-ledger.json'), {})
        pt15 = jload(os.path.join(BASE, '09_PORTFOLIOS/Paper_Trading/PT15-ledger.json'), {})
        started = min(str(pt14.get('started') or '9999'), str(pt15.get('started') or '9999'))
        st_dt = datetime.fromisoformat(started.replace('Z', '+00:00'))
        days = round((datetime.now(timezone.utc) - st_dt).total_seconds() / 86400, 2)
        closed14 = [t for t in pt14.get('trades', []) if t.get('exit')]
        closed15 = [t for t in pt15.get('trades', []) if t.get('exit')]
        n_closed = len(closed14) + len(closed15)
        # value open positions at current market so GATE2 becomes computable once time horizon passes
        def val_positions(led):
            # PT14/15 schema: positions carry sym/entry/size(usd notional); value = size * px/entry
            tot = 0.0
            detail = []
            try:
                import portfolios as _pf
                for p in led.get('positions', []):
                    px = _pf.px(p.get('sym'))
                    if px and p.get('entry'):
                        v = float(p.get('size') or 0) * px / float(p['entry'])
                        tot += v
                        detail.append({'sym': p.get('sym'), 'value_usd': round(v, 2)})
            except Exception:
                pass
            return tot, detail
        v14, d14 = val_positions(pt14)
        v15, d15 = val_positions(pt15)
        eq14 = float(pt14.get('cash') or 0) + v14
        eq15 = float(pt15.get('cash') or 0) + v15
        # combined return vs BTC since inception: need BTC price at inception — approximate from
        # portfolio-performance benchmark series first row after inception
        btc_then = 49282.7  # measured historical fact: BTC 1h close at Dec-27 23:00 UTC inception candle
        try:
            perf_rows = lines_jsonl(os.path.join(TSBASE, 'portfolio-performance.jsonl'))
            for pr in perf_rows:
                if str(pr.get('ts', '')) >= started[:16]:
                    btc_then = pr.get('btc_px') or pr.get('BTC')
                    break
        except Exception:
            pass
        # no network in compute path: derive BTC benchmark return from the LOCAL PT2
        # performance series (itself the passive-BTC portfolio). Fetching live prices here
        # previously hung the whole daemon on a network call — zombie failure mode.
        btc_ret = None
        btc_err = None
        try:
            perf2 = lines_jsonl(os.path.join(TSBASE, 'portfolio-performance.jsonl'))
            pt2_then = None
            pt2_now = None
            for pr in perf2:
                if pr.get('PT2') is not None:
                    if pt2_then is None and str(pr.get('ts', '')) >= started[:13]:
                        pt2_then = float(pr['PT2'])
                    pt2_now = float(pr['PT2'])
            if pt2_then and pt2_now:
                btc_ret = pt2_now / pt2_then - 1
            else:
                btc_err = 'pt2 series endpoints missing'
        except Exception as _e:
            btc_err = repr(_e)[:120]
        comb_ret = (eq14 + eq15) / 400 - 1
        xs = round((comb_ret - btc_ret) * 100, 2) if btc_ret is not None else None
        meas2 = {'days_since_start': days, 'closed_trades': n_closed,
                 'pt14_equity_now': round(eq14, 2), 'pt15_equity_now': round(eq15, 2),
                 'combined_return': round(comb_ret, 4),
                 'btc_return_same_window': round(btc_ret, 4) if btc_ret is not None else None,
                 'excess_vs_btc_pp': xs,
                 'open_positions': {'pt14': d14, 'pt15': d15},
                 'note': 'equity valued at current market including open positions; benchmark = BTC since inception candle', 'btc_err': btc_err}
        if days < 14 or n_closed < 5:
            v2 = 'INSUFFICIENT_DATA'
        else:
            v2 = 'INSUFFICIENT_DATA'  # honest: cannot compute net-vs-btc without full lifecycle valuation yet
            meas2['note'] += '; lifecycle valuation not yet implementable with confidence'
        gates['GATE2_shadow_portfolios_beat_btc'] = {
            'definition': 'PT14/PT15 combined equity beats passive BTC net-of-cost over >= 14 days with >= 5 closed trades',
            'measurement': meas2, 'effective_n': n_closed, 'verdict': v2, 'evaluated_at': evaluated,
            'reason': f'{days} days elapsed (<14) or insufficient closed trades',
        }
    except Exception as e:
        gates['GATE2_shadow_portfolios_beat_btc'] = {'definition': '...', 'measurement': {'error': repr(e)}, 'effective_n': 0, 'verdict': 'INSUFFICIENT_DATA', 'evaluated_at': evaluated, 'reason': 'data unavailable'}

    # GATE3: net expectancy positive with n>=20 closed PT1 trades
    ex = d['execution_metrics']
    ne = ex.get('net_expectancy_per_closed_trade_usd')
    n_trades = ex.get('closed_trade_count') or 0
    if n_trades < 20:
        v3 = 'INSUFFICIENT_DATA'
    else:
        v3 = 'PASS' if (ne or 0) > 0 else 'FAIL'
    gates['GATE3_net_expectancy_positive'] = {
        'definition': 'mean net PnL per closed PT1 trade > 0 with n>=20',
        'measurement': {'net_expectancy_usd': ne, 'closed_trades': n_trades},
        'effective_n': n_trades, 'verdict': v3, 'evaluated_at': evaluated,
        'reason': f'n={n_trades} (<20 required)' if n_trades < 20 else f'expectancy {ne}',
    }

    # GATE4: prediction skill — Brier < 0.25 AND BSS > 0 with n>=30
    pm = d['prediction_metrics']
    n_scored = pm.get('scored_predictions') or 0
    brier = pm.get('brier_score')
    bss = pm.get('brier_skill_score_vs_baserate')
    if n_scored < 30:
        v4 = 'INSUFFICIENT_DATA'
    else:
        v4 = 'PASS' if (brier is not None and brier < 0.25 and bss is not None and bss > 0) else 'FAIL'
    gates['GATE4_prediction_skill'] = {
        'definition': 'Brier < 0.25 AND Brier Skill Score > 0 vs point-in-time base-rate, n>=30 scored',
        'measurement': {'brier': brier, 'brier_se': pm.get('brier_score_se'), 'bss': bss, 'scored_n': n_scored},
        'effective_n': n_scored, 'verdict': v4, 'evaluated_at': evaluated,
        'reason': f'n={n_scored} (<30 required); current brier {brier}, bss {bss}' if n_scored < 30 else 'computed',
    }

    verdicts = [g['verdict'] for g in gates.values()]
    n_pass = sum(1 for v in verdicts if v == 'PASS')
    return {
        'gates': gates,
        'n_pass': n_pass,
        'n_total': len(gates),
        'overall': 'BLOCKED',
        'policy': 'Passing research gates never automatically enables real-money trading. Real-money deployment requires owner decision; the system never approves its own deployment.',
        'evaluated_at': evaluated,
    }


def markdown(d):
    pm = d['prediction_metrics']; pf = d['portfolio_metrics']; ex = d['execution_metrics']; cf = d['counterfactual_metrics']; rv = d['rule_versioning']
    lines = [
        '# Learning Metrics Dashboard', d['ts'], '',
        '## Prediction quality',
        f"- Brier score: {pm['brier_score']} ({pm['brier_note']}), scored n={pm['scored_predictions']}, open={pm['open_predictions']}",
        f"- Naive-0.5 Brier comparator: {pm.get('naive_brier_05')} — skill requires my Brier clearly BELOW this",
        f"- Brier Skill Score vs lookahead-free base-rate: {pm.get('brier_skill_score_vs_baserate')} ({pm.get('bss_note')})",
        f"- Confidence calibration buckets: {json.dumps(pm['confidence_calibration'], ensure_ascii=False)}",
    
        '', '## Portfolio quality',
        f"- Alpha vs BTC: {pf['alpha_vs_btc_usd']} USD ({pf['alpha_vs_btc_pct_of_initial']}% of initial)",
        f"- Alpha vs CASH (honesty benchmark): {pf.get('alpha_vs_cash_usd')} USD — negative means doing-nothing beats the system",
        f"- PT1 max drawdown since start: {pf['pt1_max_drawdown_pct_since_inception']}%",
        '', '## Execution quality',
        f"- Net expectancy / closed trade: {ex['net_expectancy_per_closed_trade_usd']} USD",
        f"- Net expectancy / $100 notional: {ex['net_expectancy_per_100_notional']}%",
        f"- Explicit cost drag: {ex['explicit_costs_all_trade_actions']} USD = {ex['cost_drag_pct_of_current_equity']}% of current equity; rolling-7d {ex['cost_drag_rolling_7d_pct_of_current_equity']}%",
        '', '## Rejection / MFE-MAE quality',
        f"- Rejection outcomes labeled: {d['rejection_metrics']['labeled_outcomes']}; mean forward return {d['rejection_metrics']['mean_forward_return_pct']}%; protective rate {d['rejection_metrics']['protective_rate']}",
        f"- MFE/MAE closed n={d['mfe_mae_metrics']['closed_n']}; mean MFE {d['mfe_mae_metrics']['mfe_mean_pct']}%; mean MAE {d['mfe_mae_metrics']['mae_mean_pct']}%; capture mean {d['mfe_mae_metrics']['capture_ratio_mean']}",
        f"- MFE optimization: {d['mfe_mae_metrics']['optimization_status']}",
        '', '## Counterfactual quality',
        f"- Approx counterfactual PnL if held: {cf['approx_counterfactual_pnl_usd_if_held']} USD ({cf['note']})",
        '', '## Rule versioning / out-of-sample',
        f"- Rules total={rv['total_rules']}, active={rv['active_rules']}, deprecated={rv['deprecated_rules']}, evidence-tagged={rv['rules_with_any_validation_evidence']}",
        f"- Out-of-sample validated rules: {rv['out_of_sample_validated_rules']} — {rv['out_of_sample_note']}",
        '', '## Validation architecture',
        f"- Hypothesis graveyard entries: {d['validation_coverage']['hypothesis_graveyard_entries']}",
        f"- Multiple-testing strict BH q10 passes: {d['validation_coverage']['multiple_testing']['strict_bh_q10_passes']} / {d['validation_coverage']['multiple_testing']['tests']} funding family tests",
        f"- Current regime: {d['validation_coverage']['current_regime']}",
        '- Cash posture shadow: active; flatness is scored as an active decision at +1h/+4h/+24h',
        '', '## Real-money readiness gates (computed, machine-readable — v1)',
    ]
    rmr = d.get('real_money_readiness', {})
    for gname, g in (rmr.get('gates') or {}).items():
        lines.append(f"- {gname}: {g['verdict']} — {g['reason']} (n={g.get('effective_n')})")
    lines += [
        f"- Verdict: {rmr.get('n_pass')}/{rmr.get('n_total')} gates PASS. Overall: {rmr.get('overall')}.",
        f"- Policy: {rmr.get('policy')}",
        '- No timeline predictions: gates flip when evidence flips them, not on schedule.',
    ]
    return '\n'.join(lines) + '\n'


def atomic_write(path, text):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(text)
    os.replace(tmp, path)


def cycle():
    d = compute()
    atomic_write(OUT_JSON, json.dumps(d, indent=1, ensure_ascii=False))
    atomic_write(OUT_MD, markdown(d))
    print('learning metrics written', flush=True)


if __name__ == '__main__':
    while True:
        try:
            cycle()
        except Exception as e:
            print('learning metrics err', repr(e), flush=True)
        time.sleep(900)
