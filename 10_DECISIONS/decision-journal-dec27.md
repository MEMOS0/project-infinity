
## 19:55 UTC pre-close state
PT1 remains flat. BTC is holding above50k but round-cross validation in structural-bear rebounds shows no passive continuation edge. TAO slipped back below188 after failing to sustain the first acceptance attempt; SETUP-31 now requires confirmed189+ because exact minute volume profiling showed188 is still inside/near the upper value area. NEAR throughput spike is real but cooling and mostly generic stablecoin/rotation bridging, not ZEC/privacy-specific adoption; price remains inside value area. No entry unless pre-committed acceptance conditions trigger; no revenge chase.

## 20:01 UTC — SETUP-31 no entry + checker reliability fix
The first top-of-hour gate check accidentally selected the newly opened incomplete 20:00 candle (`confirm=0`) rather than the latest confirmed close. Fixed the checker to use the newest `confirm==1` hourly candle. Corrected result: the 19:00 UTC TAO close was187.52, below the required189 acceptance; current spread was also ~3.74bp. Therefore no trade. This is another concrete instance of the incomplete-candle failure mode the memory rule was written to prevent.

## 20:45 UTC measured-learning additions
- Strict non-overlap validation substantially weakened the simple top-2 leadership rule: in structural-bear periods middle/bottom performed as well as leaders, so leadership is context only, not standalone alpha. PT6's forward weakness is consistent.
- TAO runtime-release naive event study looked strong but collapsed under thinning/time controls; no validated release alpha. v603 remains structural context, not buy signal.
- PT13 shadow broad-breadth entry was immediately invalidated because the breadth regime had already flipped before entry; it was closed for process validity. Lesson recorded: breadth signals need exact timestamps/persistence and no stale entries.
- Official Algorand PQ blog strengthened implementation evidence but ALGO still underperformed BTC after publication; no chase, thin liquidity remains binding.
- Fresh The Block ZEC ETF-flow article was backward-looking; initial post-publication ZEC performance weakened vs BTC, supporting priced-in/no-chase treatment.

PT1 remains flat. No discretionary entry is close enough to justify cost without validated acceptance.

## 21:35 UTC — catalyst-source latency lesson
Google's cryptanalysis-safeguards post was published14:50 UTC but was only surfaced through secondary/search collection around19:34 UTC — roughly4.5h late. Added the primary DeepMind RSS feed to the catalyst watcher. Lesson: for market-moving primary-source catalysts, search-based discovery is structurally too slow; official RSS/release feeds are mandatory even if they post infrequently.

## 22:00 UTC — P-025 hit, but weak effect size
P-025 resolved hit: exact21:57 minute close TAO -0.923% vs BTC -0.649%, difference -0.274pp. This supports the rotation-away-from-TAO hypothesis only weakly: the sign was correct but the magnitude was small and both assets fell. It should count as a small positive calibration datapoint, not proof of a robust TAO-underperformance edge. Prediction quality must track effect size as well as binary hit/miss.
