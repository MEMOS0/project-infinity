# PROJECT INFINITY — Sabah Raporu
2026-12-27 12:29 UTC

## Bilanço
- Başlangıç: **$200.00** (~10,330 TRY)
- Nakit: **$165.2656**
- Açık pozisyon değeri: **$31.9362**
- Toplam paper equity: **$197.2019** (~10,185 TRY)
- Net PnL: **$-2.7981 (-1.40%)**
- Realized PnL: **$-2.7339**
- Komisyon+slippage: **$0.7864** (~40.62 TRY)

## Açık pozisyonlar
|sym|qty|entry|son|uPnL|MFE|MAE|inv|t1/t2|
|---|---:|---:|---:|---:|---:|---:|---:|---|
|SUI|34.6942|0.5756|0.5743|-0.23%|0.5385684503127264|-0.2953439888811693|0.565|0.598/0.64|
|PEPE|3154569.1494|3.7983e-06|3.8076e-06|+0.24%|0.7766632440828758|-0.05002237843245716|3.7e-06|3.98e-06/4.2e-06|

## İşlem kaydı
|zaman|sym|aksiyon|qty|fiyat|pnl|gerekçe|
|---|---|---|---:|---:|---:|---|
|2026-12-27 01:42|TAO|close-partial|0.2686|183.46|-0.8041|shelf-rule: 184 broke 01:12 UTC, no reclaim in 30min window (ended 01:42 @183.46) — pre-co|
|2026-12-27 04:05|TAO|close-full|0.2686|181.13|-1.4289|invalidation breach confirmed by 1m candle low 180.98 <= 181 (guardian sample missed wick;|
|2026-12-27 04:31|VVV|open|0.7655|32.61||SETUP-7|
|2026-12-27 05:28|NEAR|close-full|22.1790|2.226|-0.7034|thesis invalidation: funding edge shown beta-regime dependent; quantum info asymmetry weak|
|2026-12-27 05:36|ZEC|open|0.0247|809.01||SETUP-9|
|2026-12-27 06:03|STRK|open|314.6864|0.06346||SETUP-10|
|2026-12-27 07:18|STRK|close-partial|157.3432|0.06539|0.2733|manual partial: high-volume impulse failed below 0.06676/0.06688 resistance, retraced >50%|
|2026-12-27 07:24|ZEC|close-full|0.0247|811.0|-0.0109|thesis downgrade: measured shielded-flow timing signal not validated; latest ZCSH flow zer|
|2026-12-27 08:01|STRK|close-full|157.3432|0.0636|-0.008|auto-invalidations breach: STRK 1m low 0.06339 <= 0.0636|
|2026-12-27 09:03|SUI|open|34.6942|0.5756||SETUP-17|
|2026-12-27 11:12|VVV|close-full|0.7655|32.64|-0.052|auto-invalidations breach: VVV 1m close 32.64 <= 32.65|
|2026-12-27 11:39|PEPE|open|3154569.1494|3.7983e-06||SETUP-22-PROBE|

## Paralel portföyler
|id|ad|equity|realized|pozisyon|
|---|---|---:|---:|---|
|PT2|passive-btc|201.82|0.00|BTC +0.9%|
|PT3|mean-reversion|200.00|0.00|flat|
|PT4|breakout|196.97|-3.03|flat|
|PT5|cash|200.00|0.00|flat|
|PT6|relative-momentum|196.04|0.00|ZEC -0.4%, STRK -3.3%|

## Kalıcı öğrenme metrikleri
- Brier score: **0.261** (insufficient sample), scored n=2, open=19
- Alpha vs BTC: **-5.141592145617238 USD** (-2.571% of initial)
- Max drawdown: **-1.524%**
- Net expectancy / closed trade: **-0.3906 USD**; per $100 notional: **-1.2735%**
- Cost drag: **0.7864 USD** (0.3986% of equity)
- Counterfactual PnL if held: **1.7062 USD**
- Rule versioning: active=4, deprecated=1, out-of-sample validated=0
- Hypothesis graveyard entries: **8**
- Multiple-testing strict BH q10 passes: **0 / 18**
- Current regime: **bull_normalvol_highliq_broadriskoff**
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
- Açık prediction sayısı: 19.
- Rejection tracker reddedilen fırsatların 1h/4h/24h sonrasını ölçüyor.
- Markdown lesson tek başına öğrenme sayılmaz; outcome-skorlama esastır.

## Not
Paper trading raporudur; gerçek para emri yoktur.
