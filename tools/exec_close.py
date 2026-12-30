"""Paper-trade execution helper — close full or partial position with Binance-realistic costs."""
import json, sys, os
sys.path.insert(0,'tools')


def slippage_floor_bp(sym):
    # Cost model v2: evidence-based minimum latency/spread cost per side for small paper orders.
    # Median multi-venue spreads show BTC/ETH are far tighter than thin alts; a flat 5bp floor
    # overestimates majors but underestimates chaotic thin assets. Tiers are deliberately conservative.
    tiers={'BTC':1.0,'ETH':1.0,'SOL':2.0,'ZEC':2.0,'TAO':2.5,'PEPE':2.5,'SUI':3.0,'NEAR':3.0,'STRK':5.0,'ALGO':5.0,'VVV':5.0}
    return tiers.get(sym,4.0)

def close(sym, frac=1.0, reason='', px=None):
    led = json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
    import urllib.request
    def getx(url):
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        return json.loads(urllib.request.urlopen(req, timeout=12).read())
    if px is None:
        px = float(getx(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]['last'])
    for p in led['positions']:
        if p['sym'] == sym:
            orig_qty = p['qty']
            qty = orig_qty * frac
            gross = qty * px
            try:
                import exec_open
                micro = exec_open.microstructure(sym)
                spread_bp = micro.get('spread_bp') or 0
                typ_spread_bp = exec_open.typical_spread_bp(sym) or 0
                slippage_bp = max(slippage_floor_bp(sym), spread_bp / 2.0, typ_spread_bp / 2.0)
            except Exception:
                slippage_bp = 5.0
            cost_rate = (10.0 + slippage_bp) / 10000.0
            total_exit_cost = gross * cost_rate
            net = gross - total_exit_cost
            cost_basis = qty * p['entry']
            # remaining-cost-basis accounting v2 (integrity phase-5 fix):
            # allocate from the position's REMAINING entry-fee balance, proportional to the
            # fraction of the remaining position closed. Invariant: sum(alloc) + remaining == original fee.
            # Previously: alloc = full_original_fee * frac, so a 50% close followed by a full close
            # charged 0.5x + 1.0x = 1.5x the entry fee (confirmed in production ledger, TAO Dec-27).
            qty_before = float(p['qty'])
            if p.get('entry_fee_remaining') is not None:
                fee_basis = float(p['entry_fee_remaining'])
            else:
                est_orig = float(p.get('fees_usd') or (qty_before * float(p['entry']) * 0.0015))
                prior_alloc = sum(float(t.get('entry_cost_alloc') or 0) for t in led.get('trades', []) if t.get('sym') == sym)
                fee_basis = max(0.0, est_orig - prior_alloc)
            share = (qty / qty_before) if qty_before else 1.0
            entry_cost_alloc = fee_basis * share
            p['entry_fee_remaining'] = max(0.0, fee_basis - entry_cost_alloc)
            pnl = net - cost_basis - entry_cost_alloc  # proportional entry costs
            led['cash_usd'] += net
            p['qty'] -= qty
            trade = {'sym': sym, 'action': 'close-partial' if frac<1 else 'close-full', 'qty': qty, 'entry': p['entry'], 'px': px, 'net': net, 'pnl': pnl, 'exit_cost': total_exit_cost, 'entry_cost_alloc': entry_cost_alloc, 'reason': reason, 'setup_id': p.get('setup_id'), 'ts': __import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(), 'status': 'closed'}
            led.setdefault('trades', []).append(trade)
            if p['qty'] < 1e-9:
                led['positions'].remove(p)
            # atomic write (phase-11): write-temp-then-replace prevents torn ledgers on interruption
            import tempfile as _tf
            _dir = '09_PORTFOLIOS/Paper_Trading'
            _fd, _tmp = _tf.mkstemp(dir=_dir, suffix='.tmp')
            with os.fdopen(_fd, 'w') as _f:
                json.dump(led, _f, indent=1)
            os.replace(_tmp, os.path.join(_dir, 'PT1-ledger.json'))
            # user-mandated post-exit learning: every close gets counterfactual tracking automatically
            cf_path = '10_DECISIONS/counterfactuals.json'
            try:
                cfs = json.load(open(cf_path))
            except Exception:
                cfs = []
            cfs.append({'sym': sym, 'exit_px': px, 'frac': frac, 'reason': reason, 'exit_ts': trade['ts'], 'checks': {}})
            json.dump(cfs, open(cf_path, 'w'), indent=1)
            print(f"CLOSED {frac*100:.0f}% {sym}: qty {qty:.4f} @ {px} net ${net:.2f} pnl ${pnl:+.2f} — {reason}")
            return
    print(f"no position {sym}")

if __name__ == '__main__':
    close(sys.argv[1], float(sys.argv[2]) if len(sys.argv)>2 else 1.0, sys.argv[3] if len(sys.argv)>3 else '')
