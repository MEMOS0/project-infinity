"""h24 episode decision report — run after h24 outcomes land.
Produces: mean xs, pos rate, comparison to pre-registered expectations,
shadow ledger reconciliation vs measured outcomes, scoreboard state."""
import json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

def main():
    rows = [json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/violence-print-outcomes.jsonl')]
    cts = sorted(set(r['candle_time'] for r in rows if r.get('candle_time', '').startswith('2027-01')))
    print('=== H24 EPISODE DECISION REPORT ===')
    for ct in cts:
        ep = [r for r in rows if r.get('candle_time') == ct and r.get('direction') == 'down']
        h24 = [r for r in ep if r.get('mark_h') == 24 and r.get('fwd_xs') is not None]
        if not h24:
            continue
        xs = [r['fwd_xs'] for r in h24]
        raw = [r['fwd_raw'] for r in h24 if r.get('fwd_raw') is not None]
        pos = sum(1 for x in xs if x > 0) / len(xs) * 100
        print(f'{ct}: h24 xs mean {sum(xs)/len(xs):.2f} pos-rate {pos:.0f}% n {len(xs)} | raw mean {sum(raw)/len(raw):.2f}')
        print('  per-sym xs:', sorted([(r['sym'], round(r['fwd_xs'], 2)) for r in h24], key=lambda x: x[1]))
    board = json.load(open('02_RESEARCH/forward-validation-scoreboard.json'))
    print()
    print('scoreboard verdict:', board.get('verdict'))
    print('pre-registered h24 expectation for the mega-episode: xs mean +0.8 to +2.5, pos-rate 55-70%')
    print('backward big-cluster reference: mean +0.42 pos 56% (coin-flip regime); small-cluster +1.79/62%')

if __name__ == '__main__':
    main()
