# ZEC extreme-negative funding overlap correction — Dec-27 15:40 UTC

Initial overlapping query looked exciting: ZEC funding <-0.5bp with prior24h down had n6 mean +8.43%, median +9.7%, winrate 67%.

Non-overlapping 24h-spaced events tell the truth: only n3, forward returns -4.89%, -5.58%, +16.90%; median -4.89%, winrate 33%. BTC-adjusted excess: -4.53pp, -6.11pp, +13.06pp; median -4.53pp.

Conclusion: the apparent edge was overlap/right-tail artifact. No ZEC entry justified from this interaction. This is a clean example of why overlapping event studies cannot be used for execution without non-overlap validation.
