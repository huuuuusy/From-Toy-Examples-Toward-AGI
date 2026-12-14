"""Fig. 5 of the survey: "Roadmap of Computer Vision Datasets: Evolution Across Scale, Complexity, and Applications".

A year axis of round badges and one coloured arrow per dataset category (classical small-scale, challenge and
competition, large-scale, specialized scenario, large-model era) that leaves the line below it with a short slanted
riser, so the categories climb in steps; category names in italics at the risers; the challenges (PASCAL VOC, ILSVRC,
VOT/VOTS) as light bars over the years they ran. Only selected datasets are shown. Names, years, and categories are
written in this file. Geometry is in printed points of the final figure (7.16 in wide).

Font: TeX Gyre Heros (see heros.py).
Usage: python3 scripts/figures/plot_timeline_data.py [out.pdf] [preview.png] [--check]
"""
import os, sys, itertools, colorsys
import matplotlib
matplotlib.use("pdf")
matplotlib.rcParams["pdf.fonttype"] = 42
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle, Polygon, Rectangle
from matplotlib.textpath import TextPath
import heros

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = next((a for a in sys.argv[1:] if a.endswith(".pdf")),
           os.path.join(HERE, "..", "..", "figures", "timeline-data.pdf"))
PNG = next((a for a in sys.argv[1:] if a.endswith(".png")), None)
CHECK = "--check" in sys.argv


heros.use()
FB = FontProperties(fname=os.path.join(heros.DIR, "texgyreheros-regular.ttf"))    # TeX Gyre Heros
FBI = FontProperties(fname=os.path.join(heros.DIR, "texgyreheros-italic.ttf"))    # TeX Gyre Heros Italic


# ----------------------------------------------------------------------------- palette (original hues, lower chroma)
def soften(hexc, ks):
    r, g, b = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return "#%02X%02X%02X" % tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, l, s * ks))


ORIG = {"yel": ("#FFC000", "#7F6000", 0.66), "ora": ("#F59D56", "#9C4A09", 0.72), "tea": ("#4BACC6", "#205867", 0.80),
        "pur": ("#AB9AC0", "#54426A", 1.0), "gre": ("#9DBB61", "#50632A", 0.85)}
C = {k: (soften(a, ks), soften(b, min(1.0, ks + 0.1))) for k, (a, b, ks) in ORIG.items()}
BAND = soften("#FDEBDD", 0.85)
AXC = "#1F1F1F"

# ----------------------------------------------------------------------------- sizes (pt)
W = 7.16 * 72
FS, FS_G, FS_Y = 8.0, 8.0, 7.0          # dataset / category / year font sizes
LH = 9.0                                # line pitch of stacked dataset names
LHG = 9.0                               # line pitch of category names
CAP, DESC = 0.717 * FS, 0.21 * FS       # Helvetica cap height / descender
LW = 1.4                                # coloured lines
DOT_R = 2.3
GAP = 1.4                               # dot edge -> text ink
R_Y, LW_AX, LW_CIRC = 8.5, 2.4, 0.8    # year badges / axis (as Fig. 14)

YEARS = [1998] + list(range(2004, 2027))
X_START = 3.5                           # left end of the axis (dot)
AX_TAIL = 0.75                          # axis arrow tip, in pitches after 2025
S = (W - 1.0 - X_START) / (0.5 + 23 + AX_TAIL)
X0 = X_START + 0.5 * S                  # x of the 1998 badge


def X(yr):
    """x of a (possibly fractional) year; 1998 is followed directly by 2004."""
    if yr <= 1998:
        return X0 + (yr - 1998) * S
    if yr < 2004:
        return X0 + (yr - 1998) / 6 * S
    return X0 + (yr - 2003) * S


# vertical layout (baselines of the coloured lines), y grows upwards
NAME = DOT_R + GAP + CAP + DESC         # line -> far edge of a one-line name
Y_AX = R_Y + LW_CIRC / 2 + 0.6
Y = {"yel": Y_AX + R_Y + 2.5 + NAME}
Y["ora"] = Y["yel"] + NAME + 5.0
BAND_H = CAP + 8.0
Y["tea"] = Y["ora"] + BAND_H + 3.0 + NAME
Y["pur"] = Y["tea"] + NAME + 2 * LH + 4.0 + 5.0
Y["gre"] = Y["pur"] + 2 * NAME + 2.5 + 5.0
H = Y["gre"] + NAME + 1.0

fig = plt.figure(figsize=(W / 72, H / 72))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect("equal"); ax.axis("off")

TEXTS, OBST = [], []      # (bbox, tag) for checker; obstacles as boxes

from matplotlib.backends.backend_agg import RendererAgg
_RENDERER = RendererAgg(100, 100, 72)


def _sized(prop, size):
    p = prop.copy(); p.set_size(size); return p


def text_width(s, prop, size):
    w, h, d = _RENDERER.get_text_width_height_descent(s, _sized(prop, size), ismath=False)
    return w


def ink_box(s, x, y, prop, size, ha):
    tp = TextPath((0, 0), s, size=size, prop=prop)
    e = tp.get_extents()
    w_adv = text_width(s, prop, size)
    x0 = {"center": x - w_adv / 2, "left": x, "right": x - w_adv}[ha]
    return (x0 + e.x0, y + e.y0, x0 + e.x1, y + e.y1)


def text(x, y, s, color, prop=FB, size=FS, ha="center", tag="", z=6):
    """Text placed at its baseline."""
    ax.text(x, y, s, color=color, fontproperties=_sized(prop, size), ha=ha, va="baseline", zorder=z)
    b = ink_box(s, x, y, prop, size, ha)
    TEXTS.append((b, tag or s))
    return b


def hline(x0, x1, y, color, lw=LW, arrow=True, z=3):
    tip = x1
    if arrow:
        L, hw = 6.6, 2.4
        ax.add_patch(Polygon([(x1 - L, y + hw), (x1, y), (x1 - L, y - hw)], closed=True,
                             fc=color, ec="none", zorder=z))
        x1 = x1 - L + 0.5
    ax.plot([x0, x1], [y, y], color=color, lw=lw, solid_capstyle="butt", zorder=z)
    OBST.append(((x0, y - lw / 2, tip, y + lw / 2), "line"))
    if arrow:
        OBST.append(((tip - 6.6, y - 2.4, tip, y + 2.4), "head"))


def riser(p0, p1, color, lw=LW, z=3):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=lw, solid_capstyle="round", zorder=z)
    n = 12
    for i in range(n + 1):
        t = i / n
        xx, yy = p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1])
        OBST.append(((xx - lw / 2, yy - lw / 2, xx + lw / 2, yy + lw / 2), "riser"))


def dot(x, y, color, z=5):
    ax.add_patch(Circle((x, y), DOT_R, fc=color, ec="none", zorder=z))
    OBST.append(((x - DOT_R, y - DOT_R, x + DOT_R, y + DOT_R), "dot"))


def stack(line, yr, names, side="up", row=0, dx=0.0):
    """Dot on `line` at `yr` plus names stacked away from the line (row 0 = nearest the line)."""
    lc, dc = C[line]
    x, y = X(yr), Y[line]
    dot(x, y, dc)
    for i, s in enumerate(names):
        r = row + i
        if side == "up":
            yb = y + DOT_R + GAP + DESC + r * LH
        else:
            yb = y - DOT_R - GAP - CAP - r * LH
        text(x + dx, yb, s, dc)


def group(lines, x, y_top_base, key, ha="right"):
    """Italic category name, first baseline given."""
    dc = C[key][1]
    for i, s in enumerate(lines):
        text(x, y_top_base - i * LHG, s, dc, prop=FBI, size=FS_G, ha=ha, tag="G:" + s)


# ----------------------------------------------------------------------------- year axis
x_end = X(2026) + AX_TAIL * S
ax.plot([X_START, x_end - 5], [Y_AX, Y_AX], color=AXC, lw=LW_AX, solid_capstyle="butt", zorder=2)
ax.add_patch(Polygon([(x_end - 8.0, Y_AX + 4.0), (x_end, Y_AX), (x_end - 8.0, Y_AX - 4.0)],
                     closed=True, fc=AXC, ec="none", zorder=2))
ax.add_patch(Circle((X_START, Y_AX), 1.6, fc=AXC, ec="none", zorder=2))
for yr in YEARS:
    ax.add_patch(Circle((X(yr), Y_AX), R_Y, fc="white", ec=AXC, lw=LW_CIRC, zorder=4))
    text(X(yr), Y_AX - 0.717 * FS_Y / 2, str(yr), AXC, size=FS_Y, tag="Y%d" % yr)
    OBST.append(((X(yr) - R_Y - LW_CIRC / 2, Y_AX - R_Y - LW_CIRC / 2,
                  X(yr) + R_Y + LW_CIRC / 2, Y_AX + R_Y + LW_CIRC / 2), "circle"))

# ----------------------------------------------------------------------------- lines + risers
ARROW_END = X(2026) + 0.62 * S
riser((X_START, Y_AX), (X_START + 0.12 * S, Y["yel"]), C["yel"][0])
YEL_END = X(2015) + 0.85 * S
hline(X_START + 0.12 * S, YEL_END, Y["yel"], C["yel"][0])
riser((X(2004) + 0.8 * S, Y["yel"]), (X(2005), Y["ora"]), C["ora"][0])
hline(X(2005), ARROW_END, Y["ora"], C["ora"][0])
riser((X(2008) + 0.62 * S, Y["ora"]), (X(2009) - 0.08 * S, Y["tea"]), C["tea"][0])
hline(X(2009) - 0.08 * S, ARROW_END, Y["tea"], C["tea"][0])
riser((X(2011) + 0.62 * S, Y["tea"]), (X(2012) - 0.15 * S, Y["pur"]), C["pur"][0])
hline(X(2012) - 0.15 * S, ARROW_END, Y["pur"], C["pur"][0])
riser((X(2016) + 0.68 * S, Y["pur"]), (X(2017) - 0.1 * S, Y["gre"]), C["gre"][0])
hline(X(2017) - 0.1 * S, ARROW_END, Y["gre"], C["gre"][0])


# ----------------------------------------------------------------------------- challenge spans
def band(y0, y1, yr0, yr1, label, xl, yl):
    ax.add_patch(Rectangle((X(yr0), y0), X(yr1) - X(yr0), y1 - y0, fc=BAND, ec="none", zorder=1))
    text(xl, yl, label, C["ora"][1], size=FS, tag="B:" + label)


yo = Y["ora"]
band(yo, yo + BAND_H, 2005, 2012, "PASCAL VOC", X(2006.75), yo + (BAND_H - CAP) / 2 + 0.6)
band(yo, yo + BAND_H, 2013, 2025, "VOT / VOTS", X(2019.5), yo + (BAND_H - CAP) / 2 + 0.6)
band(Y["yel"] + 2.0, yo, 2010, 2017, "ILSVRC", X(2013.5), yo - (yo - Y["yel"] - 2.0 + CAP) / 2 - 0.4)
for yr in (2005, 2010, 2012, 2013, 2017):
    dot(X(yr), yo, C["ora"][1])

# ----------------------------------------------------------------------------- datasets
# classical small-scale
stack("yel", 1998, ["MNIST"], "down", dx=6.0)
stack("yel", 2004, ["Caltech-101"], "up", dx=-5.0)
stack("yel", 2007, ["Caltech-256"], "down")
stack("yel", 2009, ["CIFAR-10"], "down")
text(X(2009), Y["yel"] + DOT_R + GAP + DESC, "CIFAR-100", C["yel"][1])
stack("yel", 2013, ["OTB-2013"], "down")
stack("yel", 2015, ["OTB-100"], "down")

# large-scale
stack("tea", 2009, ["ImageNet"], "up", dx=7.0)
stack("tea", 2014, ["MS-COCO"], "up")
stack("tea", 2015, ["ImageNet-VID"], "down", dx=-4.0)
stack("tea", 2017, ["YouTube-BB"], "down", dx=4.0)
stack("tea", 2018, ["OxUvA", "TrackingNet"], "up")
stack("tea", 2019, ["LVIS"], "down", dx=2.0)
stack("tea", 2021, ["TNL2K", "GOT-10k", "LaSOT"], "up")
stack("tea", 2022, ["DanceTrack"], "down", dx=-3.0)
stack("tea", 2023, ["MGIT", "VideoCube"], "up", dx=1.0)
stack("tea", 2024, ["VastTrack"], "down", dx=3.0)
stack("tea", 2025, ["SA-V"], "up")

# specialized scenario
stack("pur", 2012, ["KITTI"], "up")
stack("pur", 2016, ["NUS-PRO"], "down", dx=-6.5)
stack("pur", 2016, ["UAV123", "UAV20L"], "down", row=1, dx=-6.5)
stack("pur", 2017, ["DTB70"], "down", dx=6.5)
stack("pur", 2020, ["UAVDT", "BDD100K"], "up", dx=-6.0)
stack("pur", 2021, ["TOTB"], "up", dx=6.0)
stack("pur", 2024, ["BioDrone"], "up")

# era of large models
stack("gre", 2017, ["Visual Genome"], "up", dx=4.0)
stack("gre", 2022, ["LAION"], "up", dx=-4.0)
stack("gre", 2022, ["GRIT"], "down", dx=-4.0)
stack("gre", 2023, ["SA-1B"], "up", dx=4.0)
stack("gre", 2023, ["DataComp"], "down", dx=8.0)
stack("gre", 2025, ["PixMo"], "up")

# ----------------------------------------------------------------------------- category names (italic)
yy = Y["yel"]
group(["Classical Small-scale Datasets"], YEL_END + 4.0, yy - CAP / 2, "yel", ha="left")
group(["Challenge and", "Competition", "Datasets"], X(2004) + 0.8 * S, yy + NAME + 2.0 + DESC + 2 * LHG, "ora")
group(["Large-scale", "Datasets"], X(2008) + 0.3 * S, Y["tea"] + 1.0, "tea")
group(["Specialized", "Scenario", "Datasets"], X(2011) + 0.5 * S, Y["tea"] + 5.0 + 3 * LHG, "pur")
group(["Datasets in the Era of", "Large Models"], X(2016) + 0.55 * S, Y["pur"] + DOT_R + 3.0 + LHG, "gre")

fig.savefig(OUT)
if PNG:
    fig.savefig(PNG, dpi=200)
print("wrote %s  (%.3f x %.3f in), year step %.1f pt" % (OUT, W / 72, H / 72, S))

# ----------------------------------------------------------------------------- overlap check
if CHECK:
    def inter(a, b, pad=0.35):
        return a[0] < b[2] + pad and b[0] < a[2] + pad and a[1] < b[3] + pad and b[1] < a[3] + pad
    bad = 0
    for (a, ta), (b, tb) in itertools.combinations(TEXTS, 2):
        if inter(a, b, 1.3):
            print("TEXT/TEXT", ta, "|", tb); bad += 1
    for a, ta in TEXTS:
        if ta.startswith("Y"):
            continue
        for b, tb in OBST:
            if inter(a, b, 0.9):
                print("TEXT/%s" % tb, ta, ["%.1f" % v for v in b]); bad += 1
        if a[0] < 0.5 or a[2] > W - 0.5 or a[1] < 0.3 or a[3] > H - 0.3:
            print("CLIP", ta, a); bad += 1
    print("issues:", bad)
