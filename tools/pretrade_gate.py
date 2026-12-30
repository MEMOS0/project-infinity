"""Pre-trade cost/validation gate.
Usage: python tools/pretrade_gate.py SYM entry inv t1 [--probe]
Normal trades need first-target gross move >=2x dynamic roundtrip cost hurdle. Probes may pass smaller only when explicitly labeled.
"""
import sys, json
sys.path.insert(0, 'tools')
from scan import get

def typical_spread_bp(sym, rows_back=60):
    vals=[]
    try:
        for line in open('03_MARKET_INTELLIGENCE/timeseries/features.jsonl').read().strip().splitlines()[-rows_back:]:
            try:
                v=json.loads(line).get(sym,{}).get('spread_multivenue_median_bp')
                if v is not None:vals.append(v)
            except Exception:pass
    except Exception:pass
    vals.sort();return vals[len(vals)//2] if vals else None

def liquidity_snapshot(sym):
    spread_bp = depth50_imb = depth50_total = None
    try:
        d = get(f'https://www.okx.com/api/v5/market/books?instId={sym}-USDT&sz=100')['data'][0]
        bids = [(float(p), float(q)) for p, q, *_ in d['bids']]
        asks = [(float(p), float(q)) for p, q, *_ in d['asks']]
        mid = (bids[0][0] + asks[0][0]) / 2
        spread_bp = (asks[0][0] - bids[0][0]) / mid * 10000
        lo, hi = mid * 0.995, mid * 1.005
        b = sum(p*q for p,q in bids if p >= lo)
        a = sum(p*q for p,q in asks if p <= hi)
        depth50_imb = (b-a)/(b+a) if b+a else None
        depth50_total = b+a
    except Exception:
        pass
    return spread_bp,depth50_imb,depth50_total

def gate(sym, entry, inv, t1, probe=False):
    spread_bp,depth50_imb,depth50_total=liquidity_snapshot(sym)
    typ=typical_spread_bp(sym) or 0
    slippage_bp=max(5.0,(spread_bp or 0)/2.0,typ/2.0)
    side_cost_pct=(10.0+slippage_bp)/100.0
    roundtrip_cost_pct=2*side_cost_pct
    target_pct = (t1 / entry - 1) * 100
    risk_pct = (entry / inv - 1) * 100 if entry > inv else None
    rr = target_pct / risk_pct if risk_pct and risk_pct > 0 else None
    net_target_pct = target_pct - roundtrip_cost_pct
    net_risk_pct = (risk_pct + roundtrip_cost_pct) if risk_pct is not None else None
    net_rr = net_target_pct / net_risk_pct if net_risk_pct and net_risk_pct > 0 else None
    cost_multiple = target_pct / roundtrip_cost_pct
    cost_pass = cost_multiple >= 2.0 or probe
    return {
        'sym': sym, 'entry': entry, 'inv': inv, 't1': t1,
        'target_gross_pct': round(target_pct, 3),
        'stop_risk_pct': round(risk_pct, 3) if risk_pct else None,
        'reward_risk_to_t1': round(rr, 2) if rr else None,
        'net_target_after_cost_pct': round(net_target_pct, 3),
        'net_risk_after_cost_pct': round(net_risk_pct, 3) if net_risk_pct else None,
        'net_reward_risk_after_cost': round(net_rr, 2) if net_rr else None,
        'roundtrip_cost_pct': round(roundtrip_cost_pct,4),
        'slippage_bp_model': round(slippage_bp,2),
        'typical_spread_bp_recent': round(typ,2) if typ else typ,
        'cost_hurdle_multiple': round(cost_multiple, 2),
        'probe': probe,
        'cost_gate': 'pass' if cost_pass else 'fail',
        'liquidity': {'spread_bp': round(spread_bp, 2) if spread_bp else spread_bp, 'depth50_total_usd': round(depth50_total, 0) if depth50_total else depth50_total, 'depth50_imb': round(depth50_imb, 3) if depth50_imb is not None else None},
        'required_manual_checks': [
            'priced-in catalyst label: unpriced/partially/largely/uncertain',
            'measurement confidence: n/window/baseline/median/confidence grade',
            'portfolio correlation with existing beta positions',
            'size class: probe/standard/high-conviction'
        ]
    }

if __name__ == '__main__':
    probe = '--probe' in sys.argv
    args = [x for x in sys.argv[1:] if x != '--probe']
    print(json.dumps(gate(args[0], float(args[1]), float(args[2]), float(args[3]), probe), indent=1))
