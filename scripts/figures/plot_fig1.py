"""Fig. 1 of the survey: grey bars (works per year whose title or abstract contains "computer vision" and
"evaluation", left axis) and a blue line (their share of all works containing "computer vision", right axis).
Data: data/openalex_cv_evaluation.csv, retrieved from OpenAlex on 2026-10-15; 2026 is omitted as incomplete.
Each axis label is colored like its series. Printed size 3.5 x 1.55 in, 8 pt text.
Usage: python3 scripts/figures/plot_fig1.py [out_dir]"""
import csv, os, sys
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "figures")
GREY, BLUE, INK2 = "#a6a6a6", "#5b9bd5", "#404040"
FS = 8
import heros
heros.use()
plt.rcParams.update({"font.weight": "normal", "axes.labelweight": "normal", "font.size": FS, "pdf.fonttype": 42})
rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "data", "openalex_cv_evaluation.csv"))) if int(r["year"]) <= 2025]
yr = [int(r["year"]) for r in rows]; n = [int(r["cv_evaluation_works"]) for r in rows]; sh = [float(r["share_percent"]) for r in rows]
fig, ax = plt.subplots(figsize=(3.5, 1.55))
ax.bar(yr, n, width=0.5, color=GREY, lw=0, zorder=2)
ax.set_ylabel("Publications", color=INK2, labelpad=2)
ax.set_ylim(0, 8000); ax.set_yticks(range(0, 8001, 2000))
ax.set_yticklabels([""] + [str(v) for v in range(2000, 8001, 2000)])   # no "0": it sat on "1985"
ax2 = ax.twinx()
ax2.plot(yr, sh, "-", color=BLUE, lw=1.4, zorder=3)
ax2.set_ylim(0, 32); ax2.set_yticks(range(0, 33, 8))
ax2.set_yticklabels([""] + [str(v) for v in range(8, 33, 8)])
ax2.set_ylabel("Share (%)", color=BLUE, labelpad=2)
ax2.tick_params(axis="y", colors=BLUE)
ax.tick_params(axis="y", colors=INK2)
ax.grid(axis="y", color="#d9d9d9", lw=0.6); ax.set_axisbelow(True)
for a in (ax, ax2):
    for s in a.spines.values(): s.set_visible(False)
    a.tick_params(length=0, pad=1.5, labelsize=FS)
ax.spines["bottom"].set_visible(True); ax.spines["bottom"].set_color("#c8c8c8")
ax.set_xlim(1984.3, 2025.7)
ax.set_xticks(range(1985, 2026, 5)); ax.tick_params(axis="x", labelsize=FS, colors=INK2)
ax.legend([Patch(color=GREY), Line2D([], [], color=BLUE, lw=1.4)], ["Publications", "Share of CV papers"],
          loc="upper left", ncol=2, frameon=False, fontsize=FS, handlelength=1.4, columnspacing=1.2,
          handletextpad=0.4, borderaxespad=0.1)
fig.subplots_adjust(left=0.14, right=0.87, top=0.955, bottom=0.135)
fig.savefig(os.path.join(OUT, "papers.pdf")); print("done")
