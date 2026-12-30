
## TAO aggressive-buy vs resting-depth divergence — Dec27 18:40 UTC
TAO showed strong aggressive buying (latest100 buy share ~59-72% across snapshots) while multi-venue significant depth flipped negative (~-0.69 in one snapshot) and total depth remained thin. This is not clean confirmation: market buyers can move thin price upward while resting liquidity above acts as overhead supply. Forward validation should separately condition on `buy_share high AND depth negative AND depth_total thin`; do not treat aggressive buying alone as acceptance.
