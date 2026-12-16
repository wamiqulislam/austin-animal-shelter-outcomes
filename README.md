# Beyond Adoption: Austin Animal Center

This is our Data Visualization project. We used the open intake and outcome records of Austin Animal Center (October 2013 to May 2025). We cleaned the two tables, joined them into 173,776 visits by 156,287 animals, made the data smaller, explored it and made the final charts.

**Main question:** Since 2014, how has the time animals wait for a new home changed, who carries most of that waiting, and does adoption reliably end the shelter journey?

**What we found**

1. Fewer dogs arrive but they wait longer. Dog intakes fell by 52.5% from 2019 to 2024, but the median wait for adoption went from 7 days (2019) to 27 days (2023). In 2024 it was 18 days.
2. The waiting is not shared equally. The longest 5% of dog visits hold 46.6% of all dog days, and Pit Bull-labelled dogs wait longer than other dogs in every age group.
3. Adoption is not always the end. 15.0% of adopted dogs and 5.4% of adopted cats come back within a year, most of them in the first month.

The data shows patterns and not causes. The breed label is typed by shelter staff and is not a genetic test.

## Group members

| Name | Main work |
|---|---|
| Muhammad Ahmad Amin | Data cleaning |
| Hamna Siddiqui | Integration, transformation and data reduction |
| Syeda Frozish Batool | Exploratory data analysis (EDA) |
| Syed Wamiq Ul Islam | Finding and testing the insights, explanatory analysis and final charts, actionable insights |
| Syed Ali Rizwi | Helped with the final charts, the report and the presentation |

Instructor: Dr. Gibrail Islam

## Files

| Folder or file | What is inside |
|---|---|
| `data/raw/` | The original CSV files, never changed |
| `data/cleaned/` | Cleaned intakes and outcomes |
| `data/processed/` | Joined, transformed and reduced visits and the 10% sample |
| `data/summaries/` | Small result tables used by the charts and the report |
| `notebooks/` | All steps of the project |
| `scripts/` | Functions and chart style used by the last two notebooks |
| `figures/` | EDA charts, final charts (`explanatory`) and interactive charts (`interactive`) |
| `deliverables/` | Presentation, technical report and the insights |

The interactive charts are HTML files. Open them in any browser, they also work without internet. They are also online at https://wamiqulislam.github.io/austin-animal-shelter-outcomes/

## How to run

Install the packages (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

Then run the notebooks in this order:

1. `cleaning.ipynb`
2. `integration.ipynb`
3. `transformation.ipynb`
4. `reduction.ipynb`
5. `eda.ipynb`
6. `focused_analysis.ipynb`
7. `explanatory.ipynb` (needs Chrome to save pictures of the interactive charts)

## Data source

City of Austin Open Data Portal, Austin Animal Center Intakes and Austin Animal Center Outcomes, 1 October 2013 to 5 May 2025. We removed animal names and street addresses from the tables we use for the analysis.
