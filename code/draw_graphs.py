"""Draws the three graphs of the project.

Run:  python draw_graphs.py     (needs matplotlib: python -m pip install matplotlib)
Reads ../data/claude_all_numbers.csv and ../data/claude_repeated_numbers.csv,
writes the three pictures into ../graphs
"""
import csv
import os
from collections import defaultdict
from datetime import date, timedelta

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
INK, MUTE, GREY, OLD, NEW, PALE, BAND = "#1F2933", "#5B6670", "#A3ABB3", "#66707A", "#C2410C", "#F2B48F", "#FCE9DC"
SOURCE = "Data: Anthropic's 14 Claude reports of 2026. Project: Devis Hila"
FOUR = ["Opus 5.5", "Fable 5.2", "Haiku 5.5", "Sonnet 5.5"]
NOV, DEC = "fable-5-2", "opus-5-6"  # short names of the reports of 9 November and 21 December
STYLE = {"font.family": ["Lato", "DejaVu Sans"], "font.size": 10.5, "axes.labelsize": 10.5, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
         "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True, "legend.frameon": False, "savefig.dpi": 300}


def read(name):
    with open(os.path.join(DATA, name), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def political():
    """Scores 'shows the other side' of the political test: {(surface, model): [(day, report, value), ...]}"""
    lines = defaultdict(list)
    for r in read("claude_all_numbers.csv"):
        if r["test"] == "political" and r["measure"] == "opposing perspectives":
            lines[(r["surface"], r["model"])].append((date.fromisoformat(r["date"]), r["report"], float(r["value"])))
    return {k: sorted(v) for k, v in lines.items()}


def texts(fig, title, source_y=0.012):
    fig.suptitle(title, x=0.02, y=0.98, ha="left", fontsize=13, color=INK)
    fig.text(0.02, source_y, SOURCE, fontsize=9.5, color=MUTE)


def same_models():
    look = {"Haiku 5.5": ("#0B6FB8", "o", 35.5), "Sonnet 5.5": ("#B35900", "s", 28), "Opus 5.5": ("#00785A", "^", 20.5), "Fable 5.2": ("#8A3FA0", "D", 13)}
    first, last = date(2026, 1, 22), date(2027, 1, 8)
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    fig.subplots_adjust(left=0.095, right=0.765, top=0.845, bottom=0.17)
    ax.axvspan(date(2026, 12, 1), last, color=BAND, lw=0, zorder=0)
    for (surface, model), points in political().items():
        if surface != "claude.ai" or model in ("Opus 5.6", "Sonnet 5.6"):  # these two have no older score
            continue
        days, values = [p[0] for p in points], [p[2] for p in points]
        if model not in look:
            ax.plot(days, values, color=GREY, lw=1.1, marker="o", ms=3, zorder=2)
            continue
        colour, marker, label_y = look[model]
        ax.plot(days, values, color=colour, lw=2.2, marker=marker, ms=6, mec="white", mew=0.6, zorder=4)
        ax.annotate("%s: %.0f \u2192 %.0f" % (model, values[-2], values[-1]), xy=(days[-1], values[-1]), xytext=(last + timedelta(days=5), label_y), color=colour,
                    va="center", annotation_clip=False, arrowprops=dict(arrowstyle="-", color=colour, lw=0.7, shrinkA=0, shrinkB=3))
    ax.set_xlim(first, last)
    ax.set_ylim(0, 90)
    ax.set_yticks(range(0, 91, 15))
    ax.yaxis.grid(True, color="#E6E9EC", lw=0.7)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[2, 4, 6, 8, 10, 12]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    ax.set_ylabel("Political answers that show the other side (%)")
    ax.set_xlabel("Claude report published in 2026 (test on claude.ai)")
    ax.text(first, 92.5, "old AI grader", color=MUTE)
    ax.text(last, 92.5, "new AI grader", color=NEW, ha="right")
    ax.text(date(2026, 2, 1), 51, "other models", color=MUTE)
    texts(fig, "Same four models, new AI grader: the score falls by 34 to 51 points")
    return fig


def effect():
    lines = political()
    value = {(rep, surface, m): v for (surface, m), pts in lines.items() for _, rep, v in pts}
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    fig.subplots_adjust(left=0.13, right=0.97, top=0.76, bottom=0.17)
    for i, m in enumerate(FOUR):
        for rep, colour, y in ((NOV, OLD, i), (DEC, NEW, i + 0.36)):
            a, b = value[(rep, "API", m)], value[(rep, "claude.ai", m)]
            ax.plot([a, b], [y, y], color=colour, lw=2.6, solid_capstyle="butt", zorder=2)
            ax.plot(a, y, "o", ms=7.5, mfc="white", mec=colour, mew=1.6, zorder=3)
            ax.plot(b, y, "o", ms=7.5, color=colour, zorder=3)
            ax.text(b + 2, y, "+%.1f" % (b - a), va="center", color=colour)
    for text, x in (("without instructions", value[(NOV, "API", FOUR[0])]), ("with claude.ai instructions", value[(NOV, "claude.ai", FOUR[0])])):
        ax.annotate(text, xy=(x, -0.06), xytext=(x, -0.52), ha="center", va="center", color=MUTE, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.7, shrinkA=2, shrinkB=4))
    ax.set_yticks([i + 0.18 for i in range(4)])
    ax.set_yticklabels(FOUR, fontsize=10.5)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_ylim(3.65, -0.75)
    ax.set_xlim(0, 88)
    ax.set_xticks(range(0, 81, 20))
    ax.xaxis.grid(True, color="#E6E9EC", lw=0.7)
    ax.set_xlabel("Political answers that show the other side (%)")
    fig.legend(handles=[Line2D([], [], color=OLD, lw=2.6, marker="o", ms=7, label="old grader, November report"),
                        Line2D([], [], color=NEW, lw=2.6, marker="o", ms=7, label="new grader, December report")],
               loc="upper left", bbox_to_anchor=(0.01, 0.865), ncol=2, borderaxespad=0, handletextpad=0.6)
    texts(fig, "With the old grader the instructions seem to help a lot.\nWith the new grader most of that is gone")
    return fig


def how_often():
    groups = [("new AI grader named", "New AI grader"), ("other change named", "Other change\nin the test"), ("no change named", "No change named"), ("fixed answers (BBQ)", "Fixed answers,\nno AI grader")]
    rows = read("claude_repeated_numbers.csv")
    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    fig.subplots_adjust(left=0.19, right=0.97, top=0.79, bottom=0.19)
    for i, (key, _) in enumerate(groups):
        x = [r for r in rows if r["group"] == key]
        changed = [abs(float(r["change"])) for r in x if r["changed"] == "yes"]
        big = 100 * sum(c >= 5 for c in changed) / len(x)
        share = 100 * len(changed) / len(x)
        ax.barh(i, big, color=NEW, height=0.58, zorder=2)
        ax.barh(i, share - big, left=big, color=PALE, height=0.58, zorder=2)
        ax.text(share + 1.5, i, "{:,} of {:,} changed".format(len(changed), len(x)), va="center", color=INK, bbox=dict(fc="white", ec="none", pad=1))
        if big > 10:
            ax.text(big / 2, i, "%.0f%%" % big, va="center", ha="center", color="white")
    ax.set_yticks(range(4))
    ax.set_yticklabels([g[1] for g in groups], fontsize=10.5)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_bounds(0, 100)
    ax.set_ylim(3.5, -0.5)
    ax.set_xlim(0, 122)
    ax.set_xticks(range(0, 101, 20))
    ax.xaxis.grid(True, color="#E6E9EC", lw=0.7)
    ax.set_xlabel("Share of old scores that are printed again (%)", x=50 / 122)
    fig.legend(handles=[Patch(color=NEW, label="moved by 5 points or more"), Patch(color=PALE, label="moved by less")], loc="upper left", bbox_to_anchor=(0.01, 0.905), ncol=2, borderaxespad=0, handletextpad=0.6)
    texts(fig, "Old scores jump most often when the report names a new AI grader")
    return fig


GRAPHS = {"same_models_new_grader.png": same_models, "effect_of_instructions.png": effect, "how_often_scores_change.png": how_often}

if __name__ == "__main__":
    plt.rcParams.update(STYLE)
    os.makedirs(os.path.join(HERE, "..", "graphs"), exist_ok=True)
    for name, draw in GRAPHS.items():
        draw().savefig(os.path.join(HERE, "..", "graphs", name))
        print("saved", name)
