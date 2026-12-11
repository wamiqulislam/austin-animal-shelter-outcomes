# Insights and Narrative

**Title:** *Beyond Adoption — Who Waits, How Long, and Who Comes Back at Austin Animal Center (Oct 2013 – May 2025)*

**Group members:** Muhammad Ahmad Amin · Syed Wamiq Ul Islam · Syeda Frozish Batool · Hamna Siddiqui · Syed Ali Rizwi

All numbers below were recomputed on the full visit table (173,776 visits, 156,287 animals) in
`notebooks/focused_analysis.ipynb` and are stored in `data/summaries/key_numbers.json`. Full years = 2014–2024.

## Main question

> **Since 2014, how has the time animals wait for a new home at Austin Animal Center changed, who carries most of that
> waiting, and does adoption reliably end the shelter journey?**

## Follow-up questions (in the order the analysis answered them)

1. Dog intakes halved after 2019. Did dogs then leave faster?
2. If not, is the slowdown explained by *who* arrives (age, condition, intake type, breed label) or by *how* animals leave?
3. Is waiting shared evenly, or carried by a small group? Which subgroups — and do the gaps survive age adjustment?
4. After adoption, how many animals come back, when, and is it linked to how long they waited?

## Narrative progression

| Step | Content | Evidence |
|---|---|---|
| Context | Austin Animal Center publishes every intake and outcome. Integrated into one row per visit. | 173,812 raw intakes + 173,775 raw outcomes → 173,776 visits, 99.42 % matched |
| Initial observation (EDA) | Dog intakes fell sharply after 2019 while the median stay rose and the adoption rate rose. | EDA charts `eda_02_*` |
| Insight 1 — **the shelter got slower, not busier** | Dog intakes −52.5 % (10,929 → 5,188, 2019 → 2024). Adoption rate rose 50.2 % → 63.4 %, but adoptions fell 5,483 → 3,287. Median days from intake to adoption: 7.2 (2019 cohort, 95 % CI 7.1–7.3) → 27.1 (2023, CI 25.3–28.3) → 18.0 (2024, provisional). Dogs leaving within 30 days: 87.3 % → 70.0 %. Cats did not slow down (adoption wait 32.9 → 25.1 days). | Fig 1, Fig 2, interactive trends explorer |
| Follow-up — **why?** | Holding the 2019 age, condition, intake type and breed-label mix fixed moves the 2023 adoption wait only from 27.1 to 25.3 days; the rise appears in every age group, and also in non-foster adoptions (6.2 → 21.0 days). About 47 % of the rise in *overall* stay comes from fewer quick return-to-owner exits (25.3 % → 15.0 % of dog visits; stray reclaim 27.0 % → 12.2 %). | Fig 3 |
| Insight 2 — **waiting is concentrated** | The longest 5 % of 94,017 finished dog visits (≥ 87 days) hold 46.6 % of all dog visit-days; 85 % of those visits still end in adoption. Pit Bull-labelled dogs are 17.3 % of visits but 40.3 % of the top 5 %. Within every age group they wait longer: seniors 85 vs 18 days (n = 203 vs 1,897), adults 55 vs 12, 1–3 yrs 36 vs 9, under 1 yr 9 vs 6. Gap holds under alternative label definitions and in both periods (2.5×–4.6×). | Fig 4, Fig 5, interactive subgroup explorer |
| Insight 3 — **adoption is not always the end** | Among adoptions with a full year of follow-up, 15.0 % of dogs (n = 43,874; CI 14.7–15.3) and 5.4 % of cats (n = 31,511) had another intake within 365 days; 9.0 % of dogs were back within 30 days (≈ 60 % of the year's re-entries). 80.8 % of dog re-entries arrive as owner surrenders; 72 % are adopted again. Re-entry does **not** rise steadily with the wait before adoption (13.9 % for ≤ 7 days, 16.9 % for 15–30 days, 14.7 % for 90+ days). Pit Bull-labelled dogs re-enter somewhat more (19.6 % vs 14.1 %); the difference holds in every age group under 8 but not for seniors. Foster-carer adoptions re-enter at 6.2 %. | Fig 6, Fig 7, interactive re-entry explorer |
| Connection | Pit Bull-labelled dogs wait longer and, under the age of 8, also re-enter more often. But re-entry does not rise steadily with the wait itself, which points to the match and the first weeks at home rather than the waiting time. | Figs 5 + 7 |
| Answer to main question | Waiting has become markedly longer for dogs since 2020 even as intakes halved; a small, identifiable group carries almost half of all waiting; and about one adopted dog in seven is back within a year, mostly within a month. | — |

## Recommendations (proportionate to the evidence)

1. **Report waiting time, not only the adoption rate.** A rising adoption rate coincided with ~40 % fewer dog adoptions
   and a median wait almost four times as long at the 2023 peak. Track median days-to-adoption and % placed within 30 days per intake cohort.
2. **Flag long-stay risk early.** Dogs aged 1–8 carrying a Pit Bull label are the largest identifiable long-stay group.
   Promotion, foster placement or behaviour support could start at ~30 days rather than after months. Test (do not assume)
   whether breed-neutral listings shorten waits — labels are visual guesses and should not drive decisions about an animal.
3. **Concentrate post-adoption support in the first 30 days**, when ~60 % of one-year dog re-entries occur.
   Foster-to-adopt pathways show much lower re-entry (6.2 %), worth evaluating — the association may partly reflect who uses them.
4. **Improve the data:** record return reasons, foster days vs on-site days, and capacity, so that future analyses can
   separate kennel occupancy from elapsed time and explain *why* waits changed.

## Supporting findings (report only, not on slides)

- Kitten season is stable: May is the peak month in both 2014–19 and 2021–24 (~3.5× the quietest month).
- Senior and injured dogs, and senior cats, have higher euthanasia rates (EDA section 7).
- Saturday is the peak adoption day (+43 % vs an average weekday).
- "Fixed in shelter" and "shelter-given name" look like adoption predictors but are consequences of the process (reverse causation).

## Limitations to state with every claim

- One shelter; administrative records; breed labels are not genetics; elapsed visit-days include foster time and are
  not kennel occupancy; recorded re-entry is only re-entry at this shelter and does not prove the adopter returned the
  animal; 2024 cohort is provisional (2.2 % still in care); associations only — no causal claims, including about COVID-19.
