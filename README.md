# Project Budget & Delivery Performance Analytics

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MayerAnnamaria/python-business-analytics-project/blob/main/notebooks/00_colab_setup.ipynb)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![pandas 2.x](https://img.shields.io/badge/pandas-2.x-150458)
[![tests](https://github.com/MayerAnnamaria/python-business-analytics-project/actions/workflows/tests.yml/badge.svg)](https://github.com/MayerAnnamaria/python-business-analytics-project/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)

**Python · Google Colab · pandas · Excel · Data Cleaning · PMO / Business Analytics**

A reusable, end-to-end portfolio project that transforms realistic **synthetic IT and operations project data** into decisions about budget control and project delivery. Designed for a PMO analyst, business analyst, data analyst, or IT project coordinator.

> **Data disclosure:** All included Excel workbooks are simulated for demonstration; no real employer records or proven cost savings are represented. Reports are reproducible with a fixed reference date (`2026-01-31`).

## Key findings (reporting date 31 January 2026)

| Indicator | Result |
|---|---|
| Portfolio budget variance | +2.2% (2,155,500 actual against 2,108,900 approved; N = 24 projects) |
| Projects over budget | 15 of 24 |
| Departments over budget | 4 of 6 (largest: Customer Service, +7.8%) |
| Principal sources of overspend | Labour and Software, 79% of the total overspend |
| Completed projects delivered on time | 47% (7 of 15); average delay 6.8 days |
| Open projects past their planned end date | 9 of 9 |
| Follow-up actions raised | 46 (12 high priority) in the action register |

![Budget variance by department](outputs/figures/budget_variance_by_department.png)
![Overspend by cost category](outputs/figures/overspend_by_cost_category.png)
![Delivery performance](outputs/figures/delivery_performance.png)

> These figures describe synthetic data and identify where to investigate;
> they do not establish the causes of any variance.

## Steering committee summary

| Dimension | Status | Evidence |
|---|---|---|
| Budget | Amber | Portfolio +2.2% over approved budget; 15 of 24 projects over budget |
| Schedule | Red | 47% of completed projects on time; all 9 open projects past their planned end date |
| Cost control | Amber | Labour and Software account for 79% of the total overspend |

*Status thresholds (assumed for this analysis): Budget: Green within ±2%, Amber 2–5%, Red above 5%.
Schedule: Green 80% or more on time, Amber 60–79%, Red below 60%.*

**Decisions requested**
1. **Recovery review** for the three longest-overdue open projects (PRJ-016, PRJ-017, PRJ-018;
   215 to 275 days late): approve a revised plan or a closure decision for each.
2. **Change-control check** on Labour and Software spend before further commitments are approved.
3. **Pilot** weekly cost and milestone reviews for a subset of projects, measured against a
   comparable pre-pilot period (see [Business case](docs/business_case.md)).

**KPIs for the next review:** portfolio budget variance %, on-time delivery %, number of open
overdue projects, and progress on the 12 high-priority actions in the action register.

## Business questions

| Theme | Business question | Output |
|---|---|---|
| Budget variance | Which projects and departments are over budget? | Project and cost-category variance |
| Cost optimization | Where should finance investigate unexpected spending? | Cost-category drill-down and action register |
| Delivery performance | Which completed projects missed their deadlines? | On-time percentage, delay days |
| Operational improvement | Which open projects are overdue and which milestones slip? | Project and milestone monitoring |
| Management decisions | What specific next action and KPI should be assigned? | Evidence-based action register |

## Repository structure

```text
python-business-analytics-project/
├── README.md
├── requirements.txt
├── run_analysis.py
├── .gitignore
├── data/                          # 4 synthetic Excel source files
│   ├── projects.xlsx
│   ├── budget_plan.xlsx
│   ├── actual_costs.xlsx
│   └── milestones.xlsx
├── notebooks/
│   ├── 00_colab_setup.ipynb
│   ├── 01_import_merge_excel.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_budget_optimization.ipynb
│   ├── 04_project_performance.ipynb
│   └── 05_business_recommendations.ipynb
├── src/business_analytics/
│   ├── io.py
│   ├── cleaning.py
│   ├── budget.py
│   ├── delivery.py
│   ├── recommendations.py
│   └── pipeline.py
├── tests/test_analytics.py
├── docs/data_dictionary.md
├── docs/business_case.md
└── outputs/                       # Generated CSV reports and management brief (PDF)
```

## Run it in Google Colab (recommended, nothing to install)

1. Click **Open in Colab** above and run all cells in `00_colab_setup`.
   It copies this repository into Colab and installs the libraries.
2. Open notebooks `01` to `05` in order (File / Open notebook / GitHub,
   then paste this repository's URL). Each notebook can also run on its own.
3. Results are saved as CSV reports in the `outputs/` folder.

**Using your own Excel files:** mount Google Drive in the setup notebook and point
`INPUT_DIR` to a folder with the four files listed in the [Data Dictionary](docs/data_dictionary.md).

### Example code for connecting Google Drive

```python
from google.colab import drive
drive.mount('/content/drive')
INPUT_DIR = '/content/drive/MyDrive/python-business-analytics-project/input'
```

The input folder must contain `projects.xlsx`, `budget_plan.xlsx`, `actual_costs.xlsx`, and `milestones.xlsx` with the fields listed in [Data Dictionary](docs/data_dictionary.md). For your first run, use the included `data/` files.

## Run locally (optional, for developers)

```bash
python -m pip install -r requirements.txt
python run_analysis.py --input-dir data --output-dir outputs --as-of 2026-01-31
python -m pytest -q
```

## Notebook workflow

| Notebook | Focus | Skills shown |
|---|---|---|
| `00_colab_setup` | Environment, GitHub clone, optional Drive mount | Colab setup |
| `01_import_merge_excel` | Excel inputs, grain-aware merging, schema inspection | pandas merges, validation |
| `02_data_cleaning` | Missing data, duplicates, date conversions, key validation | Data quality, reproducible cleaning |
| `03_budget_optimization` | Project variance, percent difference, cost category drivers | KPIs, aggregation, charts |
| `04_project_performance` | Late deliveries, open overdue projects, milestone monitoring | Time metrics, charts |
| `05_business_recommendations` | Findings, investigation priorities, measurable improvements | Business recommendations |

## Outputs and KPI definitions

- `budget_by_project.csv`: planned vs actual, variance and variance %. Positive means overspend.
- `budget_by_department.csv`: department-level budget overview.
- `budget_by_category.csv`: detailed cost drivers without duplicated planned amounts.
- `project_delivery.csv`: completed-project delays and open-project overdue status.
- `milestone_delivery.csv`: planned vs actual milestone outcomes.
- `action_register.csv`: rule-based priorities and follow-up measures.
- `quality_before.csv`, `quality_after.csv`: quality audit tables.
- `delivery_kpis.csv`: top-level project metrics.

A cost overrun is **not** a confirmed cause or recoverable saving. Review timing, accruals, scope and procurement decisions before drawing conclusions. See [Business Case](docs/business_case.md).

## Data cleaning decisions

- Remove **exact** duplicated rows, trim text, standardize column and identifier casing.
- Parse dates and numeric costs; fail visibly on invalid amounts, missing identifiers, or ambiguous natural keys.
- Do **not** fill missing actual completion dates: they are expected for unfinished projects.
- Investigate nulls rather than blindly applying mean or forward-fill imputation to financial values.

## Reuse with your own workbooks

Keep the same file names and required column names, or adjust `src/business_analytics/io.py` and `cleaning.py` to map your organization's data. Preserve the **grain** (one row per project, one per budget category, one per transaction, one per milestone) to avoid double counting. Confirm a consistent currency, reporting period and budget version.

## Skills demonstrated

**Python · pandas · Excel · Data validation · Financial variance analysis · Schedule analytics · PMO KPIs · Reporting · Root-cause investigation framing · Automated testing**

## Limitations

- All metrics represent illustrative synthetic data; they do not measure real organizational impact.
- Transaction costs are treated as available expenditure, not full earned-value accounting.
- Open project delays depend on the reporting cutoff; this sample uses 2026-01-31.
- Recommendations signal priorities for review; they do not prove why a variance occurred.

### Required Python Libraries

| Library | Version | Purpose |
|---------|---------|---------|
| pandas | >=2.0,<3.0 | Data cleaning, manipulation, and analysis |
| numpy | >=1.24,<3.0 | Numerical calculations and array operations |
| matplotlib | >=3.7,<4.0 | Data visualization and business charts |
| openpyxl | >=3.1,<4.0 | Importing and exporting Excel files |
| pytest | >=7,<10 | Automated testing and data validation |

## About the author

**Annamária Mayer**, IT Project Manager | Data Analyst | Python, SQL, AI Prompt Engineering

This project is part of a portfolio demonstrating data analysis, project management
and AI prompt engineering. It reflects how I approach analytical work: reproducible
methods, transparent assumptions and recommendations that management can act on.

[LinkedIn](https://www.linkedin.com/in/mayer-annamaria/) · [GitHub](https://github.com/MayerAnnamaria)
