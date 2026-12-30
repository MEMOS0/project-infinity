# performance audit (section 23) — computes full statistics when trades exist
import json, os, sys

def audit(portfolio_file='09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'):
    pf = json.load(open(portfolio_file))
    trades = [t for t in pf.get('positions',[]) if t.get('status')=='closed']
    if not trades:
        return "no closed trades yet — statistics meaningless at n=0"
    wins = [t for t in trades if t.get('realized_pnl',0)>0]
    losses = [t for t in trades if t.get('realized_pnl',0)<=0]
    total_fees = sum(t.get('fees_usd',0) for t in trades)
    out = {
        'n_trades': len(trades),
        'winrate': len(wins)/len(trades),
        'avg_win': sum(t['realized_pnl'] for t in wins)/max(len(wins),1),
        'avg_loss': sum(t['realized_pnl'] for t in losses)/max(len(losses),1),
        'total_fees': total_fees,
        'net_pnl': sum(t.get('realized_pnl',0) for t in trades),
    }
    if len(losses) and losses[0].get('realized_pnl'):
        out['profit_factor'] = abs(sum(t['realized_pnl'] for t in wins)/max(sum(t['realized_pnl'] for t in losses),0.01))
    return out

if __name__=='__main__':
    print(audit())
