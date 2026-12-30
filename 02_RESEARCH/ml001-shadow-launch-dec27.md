# ML-001 shadow launch — first machine-learned intuition layer

At 21:35 UTC Dec27, ML-001 forward shadow scoring began. It is a deliberately simple ridge regression baseline for **cross-sectional 4h BTC-adjusted asset selection**, trained only on matured labeled rows from the feature pipeline. It scores the latest feature row every15 minutes and writes predictions before outcomes are known. It has **no execution authority**.

Design choices:
- target: asset forward4h return minus BTC forward4h return, then cross-sectionally demeaned per timestamp;
- model: ridge linear baseline, not a deep network, because current effective sample size is tiny;
- leakage control: train only on rows whose 4h outcome is already matured;
- forward discipline: score now, judge later; no post-hoc narrative;
- no inverse use: if the model is negative, it is not automatically a short signal.

Initial validation warning: a first train/test split looked mildly positive (mean row corr+0.107, mean top2-bottom2 +0.226pp), but the test span was only ~3h with heavily overlapping 4h outcomes, so effective independent evidence is approximately zero/one rows. A simple 4h momentum baseline looked stronger in the same noisy window. Therefore ML-001 is **not validated** and must accumulate real forward out-of-sample rows.

First live ranking at21:35 UTC: ZEC/BCH/SUI/SOL/TAO highest, STRK/BIGTIME lowest. This is telemetry only. It is interesting because it is the first genuinely pre-registered machine-learned cross-sectional intuition layer, but it has no trading weight yet.

Forward validator added at21:38 UTC: each shadow score is frozen by `feature_ts`; after exactly4h it reconstructs BTC-adjusted forward returns from stored feature prices plus OKX minute candles, cross-sectionally demeans outcomes, and records row correlation plus top2-bottom2 spread. This means future ML-001 performance cannot be rewritten after the fact. First validation rows become available around01:35 UTC Dec28.

Coefficient inspection warns that ML-001 is currently mostly a short-horizon momentum/positioning compressor: positive coefficients on funding and distance-above-24h-low, negative coefficients on volatility and distance-below-24h-high. That is not a validated law; it is simply what the first intraday sample compressed. The first live high ranks (ZEC/BCH/SUI) should therefore be interpreted as "stronger momentum/positioning under the initial sample" rather than independent intelligence. This is exactly why the model stays shadow-only until forward validation accumulates.

## Coefficient-stability check — anti-overfitting warning
Splitting the first training day in half shows substantial instability: funding, price level, 15m/1h/24h return coefficients flip sign, and the large negative volatility coefficient shrinks from about-1.9 to-0.36. This means ML-001 is currently compressing one intraday regime, not learning stable market structure. The correct use is as a forward data-generation scaffold: accumulate scores/outcomes now, but do not trust or invert the model until coefficients and forward performance survive multiple regimes.

## Universe-consistency correction
The first two shadow rows scored 18 feature assets although training labels existed for only10 assets. That was invalid cross-domain extrapolation. The scorer is now restricted to the exact training-label universe until the labeler is deliberately expanded. Early broad-universe rows remain telemetry but should be excluded or sensitivity-flagged in validation.

To make the cross-sectional model more useful going forward, the short-outcome labeler universe was expanded with liquid majors/meme-beta assets PEPE/XRP/DOGE/ADA/BCH/DOT/UNI. BIGTIME remains excluded because liquidity/microstructure noise makes its prices poor training targets. This expansion only affects future labels; it does not retroactively validate the first model.

## Critical target bug fixed — 21:55 UTC
A review caught a serious label bug: the original labeler stored only **trailing feature-time BTC returns** in `btc`, but ML-001 was subtracting `btc_ret_4h` as if it were the forward BTC return. That meant the first training target was not true BTC-adjusted forward relative performance. This is exactly the kind of silent measurement error the system must catch before trusting ML.

Fixes applied:
- labeler now stores explicit `btc_fwd` forward outcomes;
- all existing label rows were backfilled from BTC hourly candles;
- trainer/scorer now require `btc_fwd.fwd_4h` and use true forward BTC adjustment;
- scorer restarted. The first corrected-target shadow row is at21:55:01 UTC.

All ML rows before21:55:01 are methodologically invalid for the intended target and must be excluded or separately sensitivity-flagged. They are not evidence for or against ML-001. The corrected in-sample split superficially improved, but the overlapping-test warning still applies; no trust upgrade.

## Confirmed-candle/label-consistency hardening — 21:58 UTC
A second measurement bug was found before validation began: the short-outcome labeler could use the still-forming fourth hourly candle when a feature timestamp became exactly4h old, and the independent validator used exact-minute returns rather than the same hourly label construction as training. Fixes:
- labeler now uses only confirmed hourly candles;
- existing labels were recomputed using confirmed candles:1495 rows updated,88 left unmatured/missing;
- validator now consumes the exact same `feature-short-labels` rows as training, eliminating train/evaluation target mismatch;
- pre-21:55 shadow rows remain excluded because of the earlier wrong-BTC-target bug.

This pair of fixes is more important than the model itself: it prevents a false sense of validated intelligence caused by inconsistent or incomplete labels.

## Purge validation flipped negative — key anti-overfitting save
Initial corrected-target train/test metrics looked suspiciously strong (mean row corr+0.28, top2-bottom2 positive in38/38 rows). A horizon audit showed the purge was too short: because the labeler's "4h" outcome can close up to ~5h after the feature timestamp, a4h embargo still lets training labels overlap the test window. After increasing the embargo to6h, the same test flipped negative: mean row corr-0.11, median-0.253, mean top2-bottom2-0.654pp, only14/38 positive.

This is a critical validation lesson: ML-001 is not secretly good. The apparently strong result was a leakage/purge artifact plus overlapping rows. Forward shadow scoring remains useful, but all retrospective performance claims are rejected until proper non-overlapping out-of-sample evidence exists.

The88 rows that could not yet be reconstructed from four fully confirmed hourly candles were pruned rather than left as possibly premature labels. Because the labeler keys completed work from the labels file, those rows will be regenerated naturally once their outcomes are fully confirmed. Backup copies exist before every rewrite. This keeps the training set clean instead of preserving convenient but corrupted labels.

## Feature-schema drift correction — 22:15 UTC
Another pipeline bug was fixed: the trainer/scorer took candidate feature keys only from the first label row, silently excluding later-added orderflow/multivenue features. Keys are now derived from the union of all rows, with the same95% coverage filter. Feature count rose from13 to21. Properly purged retrospective performance remains mixed/negative (mean corr+0.057, median-0.111, mean spread-0.12pp), so there is still zero validation. The correction matters because future shadow scores now use a less stale feature representation, not because performance improved.
