# Pilot protocol — draft v0.1 (approve before real collection)

## Hypothesis
A simple China-growth / Lebanon-competition score predicts later Lebanese seller adoption better than ranking by current Lebanese seller count. The latter is a popularity proxy, not verified bestseller sales. Seller adoption is not consumer demand. A 30-day pilot is exploratory and cannot establish a repeatable commercial edge by itself.

## Stage 0: feasibility
Proposed first niche: unbranded home lighting, decor and useful compact home accessories. Test 10 candidate search terms for availability of comparable source activity counts, product matching and reproducible local seller counts. Exclude counterfeit, unsafe, restricted, or ambiguous products. Do not claim candidates are trending yet.

Choose one authorized source and document the metric and its counting unit (e.g., verified units sold per 7-day window for matched product listings), timezone, observation method, search phrases, supplier deduplication and coverage. A source with only lifetime sales or incomparable rank displays cannot supply these input fields. If a qualifying source is unavailable, stop this protocol and design a new one before collecting outcome data.

Define a fixed panel of Lebanese marketplaces/shops with accessible, permitted data. Count unique active seller businesses, not duplicate listings. Freeze query variants (English/Arabic where useful), filters, product identity (function, form factor, key specs), evidence and observation procedures. Zero requires a documented complete panel search; missing is unknown.

## Stage 1: collect and lock
Before examining local outcomes or ranking scores, freeze a source-derived candidate collection rule (suggestion: first 100 eligible unique products from predetermined source/category queries and ordering; no selection by expected future outcome). Log excluded products and reasons. All 100 must have comparable China prior/recent seven-day counts ending before snapshot day, and a local seller count on one UTC snapshot date. If not feasible, stop, report the blocker and revise prospectively; do not fill with estimates.

Score = max(0, (recent China count − prior China count)/(prior China count + 10))/(1 + current local seller count). The +10 stabilizer and equal competition penalty are arbitrary, preregistered pilot choices, not learned parameters. Rank descending, break ties by ID. Select 20 positive-score products. Baseline: top 20 by current local seller count, ties by ID. Overlap allowed and reported. Freeze the entire universe, both sets and SHA-256 commitment before monitoring outcomes; publish commitment in a separately dated record for public accountability.

## Stage 2: evaluate after 30 days
On the exact due date, repeat the same local panel search. A hit is at least three net additional unique active sellers (same absolute hurdle for both groups). Report hits, misses, missing, overlap, hit-rate bounds and difference where complete. No replacement or deleting misses. Report source panel changes, seasonality, novelty, false matches and measurement errors. If a due date is missed, report missing; do not pass later observations off as timely.

Exploratory advance gate: both sets fully observed; trend hit rate >= 30%; trend hit rate at least 15 percentage points above baseline. This gate is NOT statistical significance. If it passes, preregister independent replications with fresh cohorts and a stronger baseline including actual sales where authorized. If it fails, report failure and investigate without changing the original score retrospectively. A small sample, overlapping products, seasonality and differing baseline starting counts limit inference. Compare against a starting-seller-count-matched control in a prospectively specified replication before claiming a forecasting advantage.

## Stage 3: business validation (separate experiment)
Only after data feasibility: request current supplier quotes, weight, minimum order, lead time, compliance documents and freight/customs costs. Compute contribution margin after all fulfillment, fees, returns and acquisition costs. Test a small subset against matched local controls with equivalent exposure and comparable pricing; record qualified inquiries, paid orders and net contribution. Obtain approval before spending or ordering. Never market a forecast as guaranteed or claim verified sales from ad engagement or seller counts.
