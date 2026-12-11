# Beyond Adoption — Austin Animal Center (Oct 2013 – May 2025)

Data visualization project on the City of Austin's open **Austin Animal Center Intakes** and **Outcomes** datasets.
The two tables are cleaned, joined into 173,776 shelter visits (156,287 animals), reduced, explored and turned into
an explanatory story.

**Main question:** Since 2014, how has the time animals wait for a new home changed, who carries most of that waiting,
and does adoption reliably end the shelter journey?

**Three insights**

1. **Slower, not busier.** Dog intakes fell 52.5 % from 2019 to 2024, yet the median days to adoption rose from 7.2
   (2019 cohort) to 27.1 (2023); re-weighting to the 2019 intake mix does not explain it.
2. **Waiting is concentrated.** The longest 5 % of dog visits hold 46.6 % of all dog visit-days; Pit Bull-labelled dogs
   wait longer than other dogs in every age group.
3. **Adoption is not always the end.** 15.0 % of adopted dogs and 5.4 % of adopted cats re-enter within a year, most
   within the first month.

All findings are associations; breed labels are staff-assigned, not genetic.

## Group members

Muhammad Ahmad Amin · Syed Wamiq Ul Islam · Syeda Frozish Batool · Hamna Siddiqui · Syed Ali Rizwi

## Deliverables

| File | What it is |
|---|---|
| `deliverables/Austin_Shelter_Final_Presentation.pptx` | 6-slide editable deck with speaker notes (preview: `…_preview.pdf`) |
| `deliverables/Austin_Shelter_Technical_Report.docx` / `.pdf` | 18-page technical report |
| `deliverables/insights_and_narrative.md` | Main question, follow-ups, insights, narrative, recommendations |
| `figures/explanatory/` | 8 final figures (PNG + SVG) and static captures of the interactives |
| `figures/interactive/` | 3 interactive Plotly charts (self-contained HTML, work offline) |
| `figures/eda_*.png` | 15 exploratory charts |

## Repository structure

```
data/raw/            original CSV downloads (never modified)
data/cleaned/        cleaned intakes and outcomes
data/processed/      integrated, transformed, reduced visit tables and the 10 % sample
data/summaries/      aggregates, focused_*.csv tables and key_numbers.json (single source of reported numbers)
notebooks/           cleaning → integration → transformation → reduction → eda → focused_analysis → explanatory
scripts/             analysis_utils.py (loading, definitions, statistics) and viz_style.py (chart style)
figures/             eda, explanatory and interactive charts
deliverables/        presentation, report and narrative
```

## Setup

```powershell
python -m venv .venv --system-site-packages
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m ipykernel install --sys-prefix --name austin-venv
```

`kaleido` needs Chrome or Chromium for static Plotly export.

## Run order

1. `notebooks/cleaning.ipynb`, `integration.ipynb`, `transformation.ipynb`, `reduction.ipynb`, `eda.ipynb`
2. `notebooks/focused_analysis.ipynb` — writes `data/summaries/focused_*.csv` and `key_numbers.json`
3. `notebooks/explanatory.ipynb` — final figures and interactive HTML

To execute a notebook from the command line with the project kernel (bash):

```bash
cd notebooks && JUPYTER_PATH=../.venv/share/jupyter ../.venv/Scripts/python -m jupyter nbconvert --to notebook \
  --execute --inplace --ExecutePreprocessor.kernel_name=austin-venv focused_analysis.ipynb
```

To view the interactive charts, open the HTML files in `figures/interactive/` in any browser (no internet needed).

## Data source

City of Austin Open Data Portal — *Austin Animal Center Intakes* and *Austin Animal Center Outcomes*, extract covering
1 Oct 2013 – 5 May 2025. Animal names and found addresses are removed from the analysis tables; only aggregates are
published.
