"""
Management charts for the README and steering committee reviews.

Summary: converts the CSV reports into three charts that answer the
principal management questions:
  1. Which departments are over or under budget?
  2. Which cost categories contribute most to the overspend?
  3. How reliably are projects delivered on schedule?

Each chart follows the same reporting standard: a bold headline stating the
finding, a subtitle giving the unit of measure and sample size (N), and a
source note with the reporting date, so that every figure can be verified
against the CSV reports.
"""

from pathlib import Path

import matplotlib
import matplotlib.ticker

matplotlib.use(
    "Agg"
)  # render charts to files without a display (Colab, local machines and automated tests)
import matplotlib.pyplot as plt
import pandas as pd

OVER = "#b03a2e"  # red: over budget or late (requires attention)
UNDER = "#1e8449"  # green: within budget or on time
GREY = "#5f6a6a"  # subtitles, source notes and axis labels
SOURCE = "Source: synthetic portfolio data (illustrative units), reporting date {as_of}."


def _british_date(as_of):
    """Format the reporting date in British style, for example 31 January 2026."""
    date = pd.Timestamp(as_of)
    return f"{date.day} {date:%B %Y}"


def _style(ax, title, subtitle):
    """Apply the house style: bold headline, subtitle with N, light gridlines and minimal decoration."""
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=24)
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, fontsize=10, color=GREY)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)  # remove the top and right borders for a cleaner layout
    ax.tick_params(colors=GREY)
    ax.set_axisbelow(True)


def _save(fig, path, as_of):
    """Add the source note, save the chart as a PNG image and release memory."""
    fig.text(0.01, 0.01, SOURCE.format(as_of=_british_date(as_of)), fontsize=8, color=GREY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def department_variance_chart(budget_by_project, path, as_of):
    """Chart 1: budget variance by department (%), ordered from the largest overspend."""
    data = budget_by_project.groupby("department").agg(
        planned=("planned_budget", "sum"),
        variance=("variance", "sum"),
        projects=("project_id", "nunique"),
    )
    data["variance_pct"] = 100 * data["variance"] / data["planned"]
    data = data.sort_values("variance_pct")
    over = int((data["variance_pct"] > 0).sum())

    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.barh(
        data.index,
        data["variance_pct"],
        color=[OVER if v > 0 else UNDER for v in data["variance_pct"]],
    )
    ax.axvline(0, color="black", linewidth=0.8)
    ax.grid(axis="x", color="#e5e5e5")
    _style(
        ax,
        f"{over} of {len(data)} departments exceeded their approved budget",
        f"Actual cost against approved budget, % (N = {int(data['projects'].sum())} projects, "
        f"{len(data)} departments; red: over budget)",
    )
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:+.0f}%"))
    for y, v in enumerate(data["variance_pct"]):
        ax.text(v, y, f" {v:+.1f}% ", va="center", ha="left" if v > 0 else "right", fontsize=9)
    ax.margins(x=0.2)  # reserve space so that the percentage labels are not truncated
    _save(fig, path, as_of)


def cost_category_chart(budget_by_category, path, as_of):
    """Chart 2: total variance by cost category, identifying the principal sources of overspend."""
    data = (
        budget_by_category.groupby("cost_category")
        .agg(
            variance=("variance", "sum"),
            lines=("project_id", "size"),
            projects=("project_id", "nunique"),
        )
        .sort_values("variance")
    )
    total = data["variance"].sum()
    top_two = data["variance"].nlargest(2)
    share = 100 * top_two.sum() / total if total else 0

    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.barh(
        data.index, data["variance"], color=[OVER if v > 0 else UNDER for v in data["variance"]]
    )
    ax.grid(axis="x", color="#e5e5e5")
    _style(
        ax,
        f"{top_two.index[0]} and {top_two.index[1]} account for {share:.0f}% of the total overspend",
        f"Variance against budget (actual less budget), illustrative units (N = {int(budget_by_category['project_id'].nunique())} "
        f"projects, {int(data['lines'].sum())} budget lines)",
    )
    ax.xaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter("{x:,.0f}"))
    for y, v in enumerate(data["variance"]):
        ax.text(v, y, f" {v:,.0f}", va="center", fontsize=9)
    ax.margins(x=0.15)  # reserve space so that the value labels are not truncated
    _save(fig, path, as_of)


def delivery_chart(delivery_kpis, path, as_of):
    """Chart 3: completed projects delivered on time or late, and open projects that are overdue."""
    total = int(delivery_kpis["projects"])
    completed = int(delivery_kpis["completed_projects"])
    on_time = round(completed * delivery_kpis["on_time_completed_pct"] / 100)
    late = completed - on_time
    overdue_open = int(delivery_kpis["open_overdue_projects"])
    labels = ["Completed\non time", "Completed\nlate", "Open and\noverdue"]
    values = [on_time, late, overdue_open]

    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.bar(labels, values, color=[UNDER, OVER, OVER], width=0.6)
    ax.grid(axis="y", color="#e5e5e5")
    _style(
        ax,
        f"{delivery_kpis['on_time_completed_pct']:.0f}% of completed projects were delivered on time",
        f"Projects by delivery status (N = {total} projects: "
        f"{completed} completed, {total - completed} open)",
    )
    ax.set_ylabel("Number of projects", color=GREY)
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    for x, v in enumerate(values):
        ax.text(x, v, str(v), ha="center", va="bottom", fontsize=10, fontweight="bold")
    ax.set_ylim(0, max(values) * 1.2)  # reserve space above the bars for the value labels
    _save(fig, path, as_of)


def save_all_charts(results, output_dir, as_of="2026-01-31"):
    """Create the three charts in outputs/figures/ and return their file paths."""
    figures = Path(output_dir) / "figures"
    figures.mkdir(parents=True, exist_ok=True)
    paths = {
        "department_variance": figures / "budget_variance_by_department.png",
        "cost_categories": figures / "overspend_by_cost_category.png",
        "delivery": figures / "delivery_performance.png",
    }
    department_variance_chart(results["budget_by_project"], paths["department_variance"], as_of)
    cost_category_chart(results["budget_by_category"], paths["cost_categories"], as_of)
    delivery_chart(results["delivery_kpis"], paths["delivery"], as_of)
    return paths
