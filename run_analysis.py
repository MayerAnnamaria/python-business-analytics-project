"""
Project Budget & Delivery Analytics: one-command report runner.

In plain terms: this script reads the four Excel files (projects, budgets,
actual costs, milestones), cleans them, compares spending against budget,
checks which projects are late, and saves the results as CSV reports
that a PMO lead or finance partner can open in Excel.

Usage:
    python run_analysis.py
    python run_analysis.py --input-dir data --output-dir outputs --as-of 2026-01-31
"""

import argparse

from src.business_analytics.charts import save_all_charts
from src.business_analytics.pipeline import run_pipeline


def main():
    # Read the settings the user typed on the command line (or use the defaults).
    parser = argparse.ArgumentParser(description="Run the budget and delivery analysis.")
    parser.add_argument(
        "--input-dir", default="data", help="Folder that holds the four Excel files."
    )
    parser.add_argument(
        "--output-dir", default="outputs", help="Folder where the CSV reports are saved."
    )
    parser.add_argument(
        "--as-of",
        default="2026-01-31",
        help="Reporting cut-off date (YYYY-MM-DD). Fixed so results are repeatable.",
    )
    args = parser.parse_args()

    # Run every stage: import, clean, budget variance, delivery delays, action list.
    results = run_pipeline(args.input_dir, args.output_dir, as_of=args.as_of)
    save_all_charts(
        results, args.output_dir, as_of=args.as_of
    )  # also save the three charts as PNG images

    # Print a short management summary so the user sees the headline numbers right away.
    kpis = results["delivery_kpis"]
    print(f"Reports saved to: {args.output_dir}/")
    for name, value in kpis.items():
        print(f"  {name}: {value}")


if __name__ == "__main__":
    main()
