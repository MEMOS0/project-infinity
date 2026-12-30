# TAO funding-sign recheck — Dec-27

Motivation: current TAO rejection logic treated positive funding as evidence that the edge was absent. That needed validation.

Method: OKX funding prints aligned to hourly candles, forward 24h BTC-adjusted returns. Thin every third print to reduce overlap. Tiny same-regime sample; hypothesis audit only.

Thinned n16:
- positive funding: n9 excess mean +1.77pp, median +1.41pp, win67%
- negative funding: n7 excess mean +0.46pp, median +1.06pp, win71%
- extreme positive: n7 mean +1.71pp, win57%
- extreme negative: n5 mean +1.23pp, win80%

Interpretation: this does **not** prove positive funding is bullish. It does show that “positive funding = no edge / bearish” is not supported in this tiny thinned sample. Funding sign alone is too unstable to use as a hard veto. This reinforces strict-BH funding downgrade: funding may be context, but cannot be a decisive gate without asset/regime/positioning interaction evidence.

Operational consequence: future TAO rejections must not cite positive funding as a standalone hard veto. They can cite cost, extension, acceptance failure, or lack of independent edge. Do not invert this result into a positive-funding long rule.
