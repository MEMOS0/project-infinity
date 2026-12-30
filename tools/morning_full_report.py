"""Generate the user-facing PROJECT INFINITY morning report from persistent records."""
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import portfolios

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_json(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except Exception:
        return default


def positions_table(led):
    rows = []
    total = 0.0
    for p in led.get('positions', []):
        if p.get('status', 'open') != 'open':
            continue
        cur = portfolios.px(p['sym'])
        val = p['qty'] * cur
        total += val
        rows.append((p, cur, val))
    return rows, total


def parallel_rows():
    rows = []
    for pid in ['PT2', 'PT3', 'PT4', 'PT5', 'PT6']:
        pf = load_json(os.path.join(BASE, '09_PORTFOLIOS/Experimental', pid + '.json'), None)
        if not pf:
            continue
        total = pf.get('cash', 0.0)
        bits = []
        for p in pf.get('positions', []):
            if p.get('status', 'open') == 'open':
                cur = portfolios.px(p['sym'])
                total += p['qty'] * cur
                bits.append(f"{p['sym']} {(cur / p['entry'] - 1) * 100:+.1f}%")
        rows.append(f"|{pid}|{pf.get('name', '')}|{total:.2f}|{pf.get('realized', 0):.2f}|{', '.join(bits) or 'flat'}|")
    return rows


def main():
    led = load_json(os.path.join(BASE, '09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'), {})
    cash = led.get('cash_usd', led.get('cash', 0.0))
    pos, pos_value = positions_table(led)
    equity = cash + pos_value
    usdtry = 51.65
    trades = led.get('trades', [])
    realized = sum(float(t.get('pnl') or 0) for t in trades)
    costs = sum(float(t.get('fees_usd') or 0) + float(t.get('exit_cost') or 0) + float(t.get('entry_cost_alloc') or 0) for t in trades)
    pred_rows = []
    try:
        pred_rows = [json.loads(x) for x in open(os.path.join(BASE, '12_PREDICTIONS/Active_Predictions/predictions.jsonl'), encoding='utf-8') if x.strip()]
    except Exception:
        pass
    open_preds = sum(1 for p in pred_rows if p.get('status', 'open') == 'open' and not p.get('resolved'))
    lm = load_json(os.path.join(BASE, '15_OPERATIONS/learning-metrics.json'), {})
    lpm = lm.get('prediction_metrics', {})
    lpfolio = lm.get('portfolio_metrics', {})
    lex = lm.get('execution_metrics', {})
    lcf = lm.get('counterfactual_metrics', {})
    lrv = lm.get('rule_versioning', {})
    lvc = lm.get('validation_coverage', {})
    excursions = load_json(os.path.join(BASE, '15_OPERATIONS/position-excursions.json'), {})
    trade_lines = []
    for t in trades:
        trade_lines.append(
            f"|{str(t.get('ts') or t.get('opened_utc', ''))[:16].replace('T', ' ')}|{t.get('sym')}|{t.get('action')}|"
            f"{float(t.get('qty') or 0):.4f}|{t.get('px') or t.get('entry')}|"
            f"{'' if t.get('pnl') is None else round(float(t.get('pnl') or 0), 4)}|{str(t.get('reason', ''))[:90]}|"
        )
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    md = f"""# PROJECT INFINITY — Sabah Raporu
{now}

## Bilanço
- Başlangıç: **$200.00** (~{200 * usdtry:,.0f} TRY)
- Nakit: **${cash:.4f}**
- Açık pozisyon değeri: **${pos_value:.4f}**
- Toplam paper equity: **${equity:.4f}** (~{equity * usdtry:,.0f} TRY)
- Net PnL: **${equity - 200:.4f} ({(equity / 200 - 1) * 100:.2f}%)**
- Realized PnL: **${realized:.4f}**
- Komisyon+slippage: **${costs:.4f}** (~{costs * usdtry:.2f} TRY)

## Açık pozisyonlar
|sym|qty|entry|son|uPnL|MFE|MAE|inv|t1/t2|
|---|---:|---:|---:|---:|---:|---:|---:|---|
"""
    for p, cur, _ in pos:
        ex = excursions.get(p.get('id'), {})
        md += f"|{p['sym']}|{p['qty']:.4f}|{p['entry']}|{cur}|{(cur / p['entry'] - 1) * 100:+.2f}%|{('' if ex.get('mfe_pct') is None else round(ex.get('mfe_pct'),2))}|{('' if ex.get('mae_pct') is None else round(ex.get('mae_pct'),2))}|{p.get('invalidation')}|{p.get('t1')}/{p.get('t2')}|\n"
    md += f"""
## İşlem kaydı
|zaman|sym|aksiyon|qty|fiyat|pnl|gerekçe|
|---|---|---|---:|---:|---:|---|
{chr(10).join(trade_lines)}

## Paralel portföyler
|id|ad|equity|realized|pozisyon|
|---|---|---:|---:|---|
{chr(10).join(parallel_rows())}

## Kalıcı öğrenme metrikleri
- Brier score: **{lpm.get('brier_score')}** ({lpm.get('brier_note')}), scored n={lpm.get('scored_predictions')}, open={lpm.get('open_predictions')}
- Alpha vs BTC: **{lpfolio.get('alpha_vs_btc_usd')} USD** ({lpfolio.get('alpha_vs_btc_pct_of_initial')}% of initial)
- Max drawdown: **{lpfolio.get('pt1_max_drawdown_pct_since_inception')}%**
- Net expectancy / closed trade: **{lex.get('net_expectancy_per_closed_trade_usd')} USD**; per $100 notional: **{lex.get('net_expectancy_per_100_notional')}%**
- Cost drag: **{lex.get('explicit_costs_all_trade_actions')} USD** ({lex.get('cost_drag_pct_of_current_equity')}% of equity)
- Counterfactual PnL if held: **{lcf.get('approx_counterfactual_pnl_usd_if_held')} USD**
- Rule versioning: active={lrv.get('active_rules')}, deprecated={lrv.get('deprecated_rules')}, out-of-sample validated={lrv.get('out_of_sample_validated_rules')}
- Hypothesis graveyard entries: **{lvc.get('hypothesis_graveyard_entries')}**
- Multiple-testing strict BH q10 passes: **{lvc.get('multiple_testing', {}).get('strict_bh_q10_passes')} / {lvc.get('multiple_testing', {}).get('tests')}**
- Current regime: **{lvc.get('current_regime')}**
- Ayrıntılı canlı dashboard: `15_OPERATIONS/learning-metrics.md`

## En iyi / en kötü kararlar
- En iyi: STRK second-hour acceptance fail olunca re-entry yapılmadı; wick/fakeout filtresi çalıştı.
- En iyi: ETH güçlü breakout hacmine rağmen close trigger bandının çok üstünde olduğu için kovalanmadı.
- En iyi: TAO wick-stop kaçırılınca manuel integrity override ile çıkıldı; guardian sonra close-through stop kuralına yükseltildi.
- En kötü: TAO ilk girişi narrative momentum ağırlıklıydı; basit breakout kovalama negatif expectancy çıktı.
- En kötü: NEAR bilgi-asimetrisi tezi yeterince taze değildi; erken çıkış doğruydu ama başlangıç güveni fazlaydı.

## Kaçırılan / reddedilen fırsatlar
- ETH late-breakout skip, STRK no-entry ve ALGO no-entry rejection tracker'a kaydedildi; 1h/4h/24h sonra kaçırma mı korunma mı ölçülecek.
- STRK'nın ilk büyük hareketi evren dışı olduğu için kaçırıldı; universe genişletildi.

## MFE/MAE ve son aktif kararlar
- Canlı MFE/MAE dashboard: `15_OPERATIONS/mfe-mae-dashboard.md`; stop/hedef optimizasyonu en az 10 temiz kapalı örnekten sonra test edilecek.
- BTC 50k acceptance risk-on teyidi verdi ama tek başına yeni pozisyon sebebi yapılmadı.
- ALGO fiyat trigger'ını geçse de funding pozitife döndüğü için probe reddedildi.
- ETH late/band dışı close nedeniyle kovalanmadı; TAO trigger alamadı; STRK acceptance fail.
- PEPE küçük negative-funding measurement probe olarak açık; SUI probe açık.

## Önemli ölçülmüş dersler
- Basit candle+volume breakout kovalamak negatif expectancy: forward24 mean -1.93%, winrate 31%.
- Funding persistence anlamlı ama asset/regime-specific: SUI/ALGO negatif funding BTC-adjusted pozitif, STRK'ta positive funding daha güçlü.
- Breakout confirmation sadece trigger'a yakın execution'da tradable; uzamış close'da kovalamak yerine retest bekle.
- VVV rolling ATH'in %5 yakınında forward24 zayıf (mean -1.62%, winrate 38%).
- VVV emission-cut Mart'ta bile mevcut burn hızıyla tam deflasyona dönmüyor.
- ETH Hegota/PQAI verified catalyst ama Dec-29 spec freeze garanti değil.
- İlk gece explicit cost drag ~0.32% sermaye; küçük scalplerde selectivity zorunlu.

## Prediction / öğrenme durumu
- Açık prediction sayısı: {open_preds}.
- Rejection tracker reddedilen fırsatların 1h/4h/24h sonrasını ölçüyor.
- Markdown lesson tek başına öğrenme sayılmaz; outcome-skorlama esastır.

## Not
Paper trading raporudur; gerçek para emri yoktur.
"""
    out = os.path.join(BASE, '15_OPERATIONS/morning-full-report.md')
    tmp = out + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(md)
    os.replace(tmp, out)
    print(md[:2000].encode('ascii', 'ignore').decode())


if __name__ == '__main__':
    main()
