"""Figs. 12-15 of the survey (leaderboard trends) from the CSVs in leaderboards/data.

Style: teal state-of-the-art line, grey "other models", model names next to points; each panel carries its dataset
name as a short tag in the upper-left corner, and the figure caption says "left"/"right". Printed width 7.16 in;
8 pt text, 9 pt panel tags; TeX Gyre Heros (see heros.py).

State-of-the-art line: peer-reviewed results with status sota; the line joins only these.
Not peer-reviewed (arXiv / code repository): open grey markers, never joined, legend "Preprint (not peer-reviewed)".
HRNetV2-W48 54.0 also appears in its peer-reviewed TPAMI version and is drawn filled.
Other models: dominated peer-reviewed points (filled grey).
Second series: PASCAL-Context 60-class results (Fig. 14 left, purple dashed line, open triangles; rows whose setting
starts with "60"), MS-COCO panoptic val2017 (Fig. 14 right, slate dashed line, open squares) and zero-shot SAM 2-based
trackers on GOT-10k (Fig. 15, ochre dashed line, diamonds).
Rows with status excluded / unverified / val-only and COCO challenge entries (MegDet) are not plotted.
The x axis runs to the end of 2026. check() reports point labels that collide with lines, points, or other labels.

Usage: python3 scripts/figures/plot_leaderboards.py [out_dir]
"""
import csv, os, sys
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "leaderboards", "data")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "figures")
FS = 8

TEAL, OTHER = "#00A087", "#d4d4d4"
VAL2017 = dict(color="#6E7891", marker="s", fill=False)     # Fig. 14 val2017 series (slate, open squares)
ZEROSHOT = dict(color="#C98A3C", marker="D", fill=True)     # Fig. 15 zero-shot SAM 2-based series (ochre diamonds)
CLS60 = dict(color="#8C6BB1", marker="^", fill=False)       # Fig. 14 PASCAL-Context 60-class series (purple, open triangles)
INK, INK2, GRID = "#3a3a3a", "#6b6b6b", "#e3e3e3"
import heros
heros.use()
plt.rcParams.update({
    "font.size": FS, "xtick.labelsize": FS, "ytick.labelsize": FS, "font.weight": "normal",
    "xtick.color": INK2, "ytick.color": INK2, "pdf.fonttype": 42,
})
PREPRINT = ("arxiv", "code repository", "unknown")
EXCLUDE = {"coco_det": ["MegDet"]}       # COCO challenge entries are not plotted
PUBLISHED_VERSION = {"HRNetV2-W48"}       # same number in the peer-reviewed TPAMI version
X_END = 2027.0                            # end of 2026
PREC = "#9a9a9a"

def load(name):
    rows = []
    for r in csv.DictReader(open(os.path.join(DATA, name + ".csv"))):
        st = r["status"].strip()
        if st.startswith(("excluded", "unverified", "val-only")) or any(x in r["model"] for x in EXCLUDE.get(name, [])):
            continue
        y, m = (r["date"].split("-")[:2] if "-" in r["date"] else (r["year"], "6"))
        r["x"] = int(y) + (int(m) - 0.5) / 12
        r["y"] = float(r["score"])
        v = r["venue"].strip().lower()
        after = v.split(";", 1)[1] if ";" in v else ""
        pre = v.startswith(PREPRINT) and (not after or "no venue" in after)   # "arXiv 2024; IEEE TIP 2026" is published
        if r["model"].strip() in PUBLISHED_VERSION:
            pre = False
        r["pre"] = pre
        r["second"] = ("[val series]" in r["model"] or "zero-shot" in r["model"]
                       or (name == "pascal_context" and r["setting"].startswith("60")))
        r["main"] = st == "sota" and not pre
        rows.append(r)
    return sorted(rows, key=lambda r: r["x"])

def panel(ax, name, ylabel, tag, labels, ylim, second_name=None, second_style=None,
          legend_main="State-of-the-art models"):
    rows = load(name)
    other = [r for r in rows if not r["main"] and not r["pre"]]
    ax.scatter([r["x"] for r in other], [r["y"] for r in other], s=14, color=OTHER, lw=0, zorder=2)
    pre = [r for r in rows if r["pre"]]
    ax.scatter([r["x"] for r in pre], [r["y"] for r in pre], s=14, facecolor="white", edgecolor=PREC, lw=0.8,
               zorder=2)
    pts = [r for r in rows if r["main"] and not r["second"]]
    ax.plot([r["x"] for r in pts], [r["y"] for r in pts], "-", color=TEAL, lw=1.3, zorder=3)
    ax.scatter([r["x"] for r in pts], [r["y"] for r in pts], s=16, color=TEAL, lw=0, zorder=4)
    pts = [r for r in rows if r["main"] and r["second"]]
    st = second_style
    if pts:
        ax.plot([r["x"] for r in pts], [r["y"] for r in pts], "--", color=st["color"], lw=1.1, dashes=(3, 1.6),
                zorder=3.5)
        ax.scatter([r["x"] for r in pts], [r["y"] for r in pts], s=15 if st["marker"] == "s" else 13,
                   marker=st["marker"], facecolor=st["color"] if st["fill"] else "white", edgecolor=st["color"],
                   lw=0.9, zorder=4.5)
    ax._chk = dict(texts=[], lines=[], pts=[(r["x"], r["y"]) for r in rows])
    for second in (False, True):
        pts = [r for r in rows if r["main"] and r["second"] == second]
        ax._chk["lines"].append([(r["x"], r["y"]) for r in pts])
    for key, text, dx, dy, ha in labels:
        r = next(r for r in rows if (r["model"] == key[1:] if key.startswith("=") else r["model"].startswith(key)))
        ax._chk["texts"].append(ax.annotate(text, (r["x"], r["y"]), xytext=(dx, dy), textcoords="offset points",
                    fontsize=FS, color=INK, ha=ha, multialignment=ha if ha != "center" else "center", linespacing=1.0, va="center" if dy == 0 else ("bottom" if dy > 0 else "top")))
    ax.set_ylim(*ylim)
    xs = [r["x"] for r in rows]
    ax.set_xlim(min(xs) - 0.4, X_END)
    ax.set_ylabel(ylabel, fontsize=FS, color=INK2, labelpad=2)
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c8c8c8")
    ax.tick_params(length=0, pad=2)
    ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(2))
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(5, steps=[1, 2, 5, 10]))
    h, l = [], []
    if other:
        h.append(Line2D([], [], marker="o", ls="", color=OTHER, markersize=4)); l.append("Other models")
    h.append(Line2D([], [], marker="o", color=TEAL, lw=1.3, markersize=4)); l.append(legend_main)
    if second_name:
        h.append(Line2D([], [], marker=st["marker"], color=st["color"], lw=1.1, ls="--", dashes=(3, 1.6),
                        markersize=3.8 if st["marker"] == "s" else 3.4, markeredgewidth=0.9,
                        markerfacecolor=st["color"] if st["fill"] else "white"))
        l.append(second_name)
    if pre:
        h.append(Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor=PREC, markeredgewidth=0.8,
                        markersize=4))
        l.append("Preprint (not peer-reviewed)")
    ax._chk["legend"] = ax.legend(h, l, loc="lower right", fontsize=FS, frameon=False, handletextpad=0.3,
              borderaxespad=0.1, labelspacing=0.15, handlelength=1.6)
    ax._chk["tag"] = ax.text(0.012, 0.985, tag, transform=ax.transAxes, ha="left", va="top", fontsize=9, color=INK,
                             zorder=5, bbox=dict(fc="white", ec="none", pad=0.6))


def check(fig, axes, fname):
    """Report point labels that touch the SOTA line, a point, another label, the legend or the panel tag."""
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    import numpy as np
    rend = FigureCanvasAgg(fig).get_renderer()
    for ax in axes:
        c = ax._chk
        T = ax.transData
        boxes = [(t.get_text(), t.get_window_extent(rend).expanded(1.0, 1.0)) for t in c["texts"]]
        others = [("legend", c["legend"].get_window_extent(rend)), ("tag", c["tag"].get_window_extent(rend))]
        for name, b in boxes:
            x0, y0, x1, y1 = b.x0 - 0.5, b.y0 - 0.5, b.x1 + 0.5, b.y1 + 0.5
            for pl in c["lines"]:
                P = T.transform(pl) if pl else []
                for (ax_, ay), (bx, by) in zip(P[:-1], P[1:]):
                    for t in np.linspace(0, 1, 40):
                        X, Y = ax_ + t * (bx - ax_), ay + t * (by - ay)
                        if x0 - 0.6 < X < x1 + 0.6 and y0 - 0.6 < Y < y1 + 0.6:
                            print("  %s %-24s touches line" % (fname, name)); break
                    else:
                        continue
                    break
            for (X, Y) in T.transform(c["pts"]):
                if x0 - 2.2 < X < x1 + 2.2 and y0 - 2.2 < Y < y1 + 2.2:
                    print("  %s %-24s touches a point" % (fname, name)); break
            for n2, b2 in boxes + others:
                if n2 != name and b.overlaps(b2):
                    print("  %s %-24s overlaps %s" % (fname, name, n2))
            ab = ax.get_window_extent(rend)
            if b.x1 > fig.bbox.x1 or b.y1 > fig.bbox.y1 or b.x0 < ab.x0 - 30:
                print("  %s %-24s clipped" % (fname, name))

def figure(fname, specs):
    fig, axes = plt.subplots(1, 2, figsize=(7.16, 2.05))
    for ax, kw in zip(axes, specs):
        panel(ax, **kw)
    fig.subplots_adjust(left=0.06, right=0.995, top=0.965, bottom=0.115, wspace=0.14)
    fig.savefig(os.path.join(OUT, fname))
    check(fig, axes, fname[:3])
    plt.close(fig)

C, L, R = "center", "left", "right"
figure("cls-result.pdf", [
    dict(name="cifar100", ylabel="Top-1 accuracy (%)", tag="CIFAR-100", ylim=(50, 100), labels=[
        ("Stochastic Pooling", "Stochastic Pooling", 4, 0, L), ("NiN", "NiN", 0, 4, C), ("ResNet-1001", "ResNet-1001", 0, -4, L),
        ("DenseNet-BC", "DenseNet", -2, 4, R), ("AutoAugment", "AutoAugment", -2, 4, R), ("GPipe", "GPipe", 2, -5, L),
        ("BiT-L", "BiT-L", 4, -1, L), ("EffNet-L2", "EffNet-L2 (SAM)", -3, 4, R)]),
    dict(name="imagenet", ylabel="Top-1 accuracy (%)", tag="ImageNet", ylim=(76, 96), labels=[
        ("ResNet-152", "ResNet-152", 4, 0, L), ("NASNet-A", "NASNet-A", -2, 4, R),
        ("ResNeXt-101 32x48d (WSL)", "ResNeXt-101 (WSL)", 3, -3, L), ("Noisy Student", "Noisy Student", -2, 4, R),
        ("ViT-G/14", "ViT-G/14", 0, 8, C), ("BASIC-L", "BASIC-L", 0, -4, C), ("OmniVec2", "OmniVec2", 2, 4, R)]),
])
figure("det-result.pdf", [
    dict(name="voc07", ylabel="mAP (%)", tag="PASCAL VOC 2007", ylim=(55, 97), labels=[
        ("R-CNN", "R-CNN", 4, -3, L), ("Fast R-CNN", "Fast R-CNN", 6, -5, L), ("SSD512", "SSD512", 4, -4, L),
        ("Faster R-CNN ResNet-101", "Faster R-CNN\n(ResNet-101)", -4, 0, R), ("RefineDet512+", "RefineDet512+", 0, 8, C),
        ("Cascade Eff-B7", "Cascade Eff-B7 NAS-FPN", 4, -2, L)]),
    dict(name="coco_det", ylabel="Box AP (%)", tag="MS-COCO test-dev", ylim=(15, 72), labels=[
        ("Fast R-CNN", "Fast R-CNN", 4, 0, L), ("Faster R-CNN ResNet-101", "Faster R-CNN", 4, -2, L),
        ("RetinaNet", "RetinaNet", 0, -4, L), ("DetectoRS", "DetectoRS", 0, -4, L), ("Swin-L", "Swin-L", -2, 4, R), ("Co-DETR", "Co-DETR", 2, 4, R)]),
])
figure("seg-result.pdf", [
    dict(name="pascal_context", ylabel="mIoU (%)", tag="PASCAL-Context", ylim=(30, 75),
         second_name="60-class protocol", second_style=CLS60, legend_main="State-of-the-art models (59 classes)", labels=[
        ("FCN-8s", "FCN-8s", 4, -3, L), ("Piecewise", "Piecewise", -8, 8, C), ("EncNet", "EncNet", -2, 4, R),
        ("HRNetV2-W48 + OCR", "HRNet+OCR", -2, 4, R), ("SenFormer", "SenFormer", 3, -3, L),
        ("ViT-Adapter-L", "ViT-Adapter-L", -8, 0, R), ("InternImage-H", "InternImage-H", 2, 4, R)]),
    dict(name="coco_panoptic", ylabel="PQ (%)", tag="MS-COCO", ylim=(25, 66),
         second_name="val2017 series", second_style=VAL2017, legend_main="State-of-the-art models (test-dev)", labels=[
        ("AUNet", "AUNet", 0, 4, C), ("MaX-DeepLab", "MaX-DeepLab", 0, -4, L), ("K-Net", "K-Net", -4, 2, R),
        ("=Mask2Former (Swin-L)", "Mask2Former", -2, 4, R), ("Mask DINO (Swin-L, single", "Mask DINO", 2, 4, L),
        ("Mask2Former + ViT-Adapter-g", "ViT-Adapter-g (DINOv2)", 2, -10, R)]),
])
figure("sot-result.pdf", [
    dict(name="lasot", ylabel="AUC (%)", tag="LaSOT", ylim=(45, 82), labels=[
        ("ATOM", "ATOM", 4, -2, L), ("DiMP-50", "DiMP", 4, -2, L), ("Siam R-CNN", "Siam R-CNN", 0, 4, C),
        ("SwinTrack", "SwinTrack-B", -2, 4, R), ("MixViT-L", "MixViT-L", 0, 4, C), ("LoRAT-g", "LoRAT-g", -2, 4, R),
        ("DTPTrack", "DTPTrack", 2, 4, R)]),
    dict(name="got10k", ylabel="Average overlap (%)", tag="GOT-10k", ylim=(52, 88),
         second_name="Zero-shot (SAM 2-based)", second_style=ZEROSHOT, labels=[
        ("ATOM", "ATOM", 4, -2, L), ("DiMP-50", "DiMP", 4, -2, L), ("Siam R-CNN", "Siam R-CNN", -2, 4, R),
        ("STARK", "STARK", -2, 4, R), ("OSTrack", "OSTrack", -2, 4, R), ("ARTrack", "ARTrack", 4, -5, L),
        ("MITS", "MITS", -2, 4, R), ("SPMTrack", "SPMTrack", -2, -4, R), ("SAMURAI", "SAMURAI", 0, 4, C),
        ("ODONet", "ODONet", 4, -4, R), ("SENTRY", "SENTRY", 0, 4, C)]),
])
print("done:", OUT)
