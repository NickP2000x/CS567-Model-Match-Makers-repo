#!/usr/bin/env python3
"""Plot participant-level medians and IQRs from analyze_csv.py output.

Requires Python 3.10+ and Matplotlib (python3 -m pip install matplotlib).
From the repository root:

    python3 paper-figures/plot_results.py

To plot another analysis snapshot:

    python3 paper-figures/plot_results.py --input /path/to/analysis-TIMESTAMP

Writes task-outcomes-final.png and routing-and-oracle-final.png beside this
script by default. Use --output to choose a different directory. Only the
aggregate condition_summary.csv is read; no participant records or model
providers are accessed. Sample sizes and values come from the CSV, not from
hard-coded study results. Missing outcomes are rejected rather than plotted
as zero. Multiple workload versions require an explicit --workload-version.
"""

import argparse
import csv
import math
from pathlib import Path


CONDITIONS = ("automatic", "override")
COLORS = ("#1F4E79", "#D97706")
NAMES = ("Automatic", "Override")


def load_summary(directory, workload_version=None):
    """Validate only the four metrics needed by the figures."""
    with (directory / "condition_summary.csv").open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    versions = sorted({r["metric"] for r in rows if r["metric"].startswith("workload:")})
    if workload_version:
        workload = "workload:" + workload_version.removeprefix("workload:")
    elif len(versions) == 1:
        workload = versions[0]
    else:
        raise ValueError("Select one --workload-version; available metrics: " + ", ".join(versions))
    metrics = ("elapsed_seconds", workload, "final_large_choice_rate", "oracle_preferred_choice_agreement")
    summaries = {}
    for metric in metrics:
        summaries[metric] = []
        for condition in CONDITIONS:
            matches = [r for r in rows if r["metric"] == metric and r["condition"] == condition]
            if len(matches) != 1:
                raise ValueError(f"Expected one {metric}/{condition} row, got {len(matches)}")
            row = matches[0]
            n = int(row["n"])
            median, q1, q3 = (float(row[key]) for key in ("median", "q1", "q3"))
            if n < 1 or not all(math.isfinite(v) for v in (median, q1, q3)):
                raise ValueError(f"Missing or invalid summary for {metric}/{condition}")
            upper = 1 if metric.endswith(("_rate", "_agreement")) else 100 if metric == workload else math.inf
            if not 0 <= q1 <= median <= q3 <= upper:
                raise ValueError(f"Invalid IQR or scale for {metric}/{condition}")
            summaries[metric].append({"n": n, "median": median, "q1": q1, "q3": q3})
    return summaries, workload


def style_axis(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#D7DEE5", linewidth=0.7, alpha=0.8)
    ax.set_axisbelow(True)


def draw_bars(ax, rows, positions, width, scale=1, percent=False):
    for row, x, color in zip(rows, positions, COLORS):
        median, q1, q3 = (row[key] * scale for key in ("median", "q1", "q3"))
        ax.bar(x, median, width=width, color=color, edgecolor="#263238", linewidth=0.7,
               yerr=[[median - q1], [q3 - median]], capsize=5,
               error_kw={"elinewidth": 1.2})
        label = f"{median:.1f}%" if percent else f"{median:.2f}"
        ax.annotate(label, (x, q3), xytext=(0, 6), textcoords="offset points",
                    ha="center", va="bottom", weight="bold", fontsize=10)


def plot_figures(summaries, workload, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.titlesize": 12, "axes.labelsize": 10})
    output.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.6))
    panels = (("elapsed_seconds", "Task completion time", "Median seconds"),
              (workload, "Adapted workload", "Median score (0–100)"))
    for ax, (metric, title, ylabel) in zip(axes, panels):
        rows = summaries[metric]
        draw_bars(ax, rows, (0, 1), 0.58)
        ax.set_xticks((0, 1), [f"{name}\n(n={row['n']})" for name, row in zip(NAMES, rows)])
        ax.set_title(title, weight="bold", pad=10)
        ax.set_ylabel(ylabel)
        ax.set_ylim(0, max(1, max(r["q3"] for r in rows)) * 1.22)
        style_axis(ax)
    fig.suptitle("Task outcomes by routing condition", fontsize=14, weight="bold", y=0.98)
    fig.text(0.5, 0.015, "Bars show participant-level medians; error bars show IQRs. Descriptive analysis only.",
             ha="center", fontsize=8.5, color="#37474F")
    fig.tight_layout(rect=[0, 0.06, 1, 0.92], w_pad=2.5)
    task_path = output / "task-outcomes-final.png"
    fig.savefig(task_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    routing_metrics = ("final_large_choice_rate", "oracle_preferred_choice_agreement")
    tick_labels = []
    for index, (metric, title) in enumerate(zip(routing_metrics,
            ("Final large-model\nchoice rate", "Oracle preferred-size\nagreement"))):
        rows = summaries[metric]
        draw_bars(ax, rows, (index - 0.17, index + 0.17), 0.34, scale=100, percent=True)
        tick_labels.append(f"{title}\nAutomatic n={rows[0]['n']}; Override n={rows[1]['n']}")
    ax.set_xticks((0, 1), tick_labels)
    ax.set_ylim(0, 123)
    ax.set_yticks(range(0, 101, 25))
    ax.set_ylabel("Participant-level median rate (%)")
    ax.set_title("Model-size selection and oracle agreement", fontsize=14, weight="bold", pad=12)
    ax.legend(handles=[Patch(facecolor=c, label=n) for c, n in zip(COLORS, NAMES)],
              frameon=False, ncol=2, loc="upper center")
    style_axis(ax)
    fig.text(0.5, 0.035, "Error bars show IQRs. Sample sizes reflect available committed choices and oracle results.",
             ha="center", fontsize=8.3, color="#37474F")
    fig.text(0.5, 0.015, "Oracle agreement is preferred-size agreement, not response-quality superiority or validated appropriate reliance.",
             ha="center", fontsize=8.3, color="#37474F")
    fig.tight_layout(rect=[0, 0.09, 1, 0.96])
    routing_path = output / "routing-and-oracle-final.png"
    fig.savefig(routing_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return task_path, routing_path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input", type=Path, default=Path(__file__).resolve().parent,
                        help="analysis directory containing condition_summary.csv (default: beside this script)")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent,
                        help="PNG output directory (default: beside this script)")
    parser.add_argument("--workload-version", help="select one survey version when multiple are present")
    args = parser.parse_args(argv)
    try:
        summaries, workload = load_summary(args.input, args.workload_version)
        paths = plot_figures(summaries, workload, args.output)
    except (OSError, ValueError, KeyError, ImportError) as exc:
        parser.exit(2, f"Cannot generate figures: {exc}\nInstall Matplotlib with: python3 -m pip install matplotlib\n")
    for path in paths:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
