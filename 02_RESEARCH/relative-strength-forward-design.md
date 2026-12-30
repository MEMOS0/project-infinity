# RELATIVE-STRENGTH STRATEGY BACKTEST AND FORWARD DESIGN — 2026-12-27 06:17 UTC

A tradable non-overlapping version of the 5d-leadership signal was tested: every 5 days, buy the top-2 assets by prior 5d return in equal weight, hold 5 days, rebalance. Universe: ZEC/TAO/NEAR/ALGO/STRK/VVV/SUI/SOL.

## headline but caveated results
- 19 non-overlapping 5d periods
- average excess vs BTC: +3.87pp per 5d
- winrate only 53% (10 positive / 9 negative)
- raw mean return +1.44% per 5d vs BTC -38.98% over full span in this particular bear-market sample
- excluding the most recent huge period: mean excess drops to +2.66pp and winrate to 50%
- excluding the single best period: mean excess drops to +1.91pp, still positive but modest
- worst period excess: -20.8pp

## honest interpretation
This is not a stable high-winrate edge. It is a fat-tail momentum/leadership effect: sometimes captures very large narrative continuation, sometimes suffers violent reversals. Suitable for a small forward-test portfolio, not oversized discretionary conviction.

## PT6 forward experiment pre-registration
Create PT6 `relative-momentum` with $200 paper equity:
- universe: ZEC/TAO/NEAR/ALGO/STRK/VVV/SUI/SOL
- every 5 days rank by prior 5 daily closes
- hold top 2 in equal weight
- realistic cost 15bp per side
- no discretionary override
- compare against PT2 passive BTC and PT1 discretionary

This forward experiment begins after the backtest was written, avoiding pretending the idea was validated before measurement.
