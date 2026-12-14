"""Fig. 10 of the survey: "Roadmap of Computer Vision Algorithms Across Three Eras".

An L-shaped main axis (pre-deep-learning era on the vertical axis, with its methods on the left; deep-learning and
large-model eras on the horizontal axis), round year badges, and branch trees grown from the axis (classification,
detection, and segmentation above, tracking below, large models off the right end). Arrow tips are aligned on the
right with a column of italic branch names; each task has one hue and a soft tinted region with its name; the
era/task legend sits at the bottom left. Nodes are placed by year of publication, through 2026, and are written in
this file. Geometry is in printed points of the final figure (7.16 in wide).

Font: TeX Gyre Heros (see heros.py).
Usage: python3 scripts/figures/plot_timeline_method.py [out.pdf] [preview.png] [--check]
"""
import os, sys, colorsys
import matplotlib
matplotlib.use("pdf")
matplotlib.rcParams["pdf.fonttype"] = 42
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle, Polygon, PathPatch
from matplotlib.path import Path
from fontTools.ttLib import TTFont
import heros

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = next((a for a in sys.argv[1:] if a.endswith(".pdf")),
           os.path.join(HERE, "..", "..", "figures", "timeline-method.pdf"))
PNG = next((a for a in sys.argv[1:] if a.endswith(".png")), None)
CHECK = "--check" in sys.argv

# ----------------------------------------------------------------------------- fonts (TeX Gyre Heros regular / italic)
heros.use()
F_R, F_I = (os.path.join(heros.DIR, "texgyreheros-%s.ttf" % s) for s in ("regular", "italic"))
FP = {"r": FontProperties(fname=F_R), "i": FontProperties(fname=F_I)}
_FT = {k: TTFont(f) for k, f in (("r", F_R), ("i", F_I))}
MET = {k: (f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm) for k, f in _FT.items()}
CAPR, ASC, DSC = 0.72, 0.74, 0.21


def tw(s, font="r", fs=8.0):
    cmap, hm, upm = MET[font]
    return sum(hm[cmap.get(ord(c), cmap[32])][0] for c in s) / upm * fs


# ----------------------------------------------------------------------------- sizes (printed pt)
W = 7.16 * 72
FS = 8.0                           # method names
P = 9.0                            # line pitch of stacks
BL, RP = 8.0, 9.0                  # branch names (italic) and their pitch
TF = 9.5                           # task names (italic)
TE = 9.5                           # era names (italic)
FY = 7.0                           # year badges
LW = 1.4                           # branch line width
DR = 2.3                           # node dot radius
RY = 8.5                           # year badge radius
AOFF, BOFF = 7.6, 7.0              # row line -> cap centre of the nearest label line (above / below)
G = 1.6                            # min. clearance between texts
CL = LW / 2 + 1.4                  # min. clearance text -> line
HC = CAPR * FS / 2


def top_above(n):                  # row line -> top of an n-line stack above it
    return AOFF + (n - 1) * P + HC + 0.02 * FS


def bot_below(n):                  # row line -> bottom (incl. descenders) of an n-line stack below it
    return BOFF + (n - 1) * P + HC + DSC * FS


BLT, BLB = CAPR * BL / 2 + 0.02 * BL, CAPR * BL / 2 + DSC * BL     # branch-name half extents
D2 = 2 * RP + G                    # two two-line branch names
D21 = 1.5 * RP + G                 # a two-line and a one-line branch name

# ----------------------------------------------------------------------------- horizontal layout
LCOL = 58.8                        # width of the pre-deep method names left of the vertical axis
XY = LCOL + 5.0                    # yellow line
XV = XY + 12.0                     # vertical axis
X2012 = XV + 21.0
RCW = 85.5                         # right column of branch names
S = (W - 1.0 - RCW - 4.0 - X2012) / (14 + 0.62)
def X(yr): return X2012 + (yr - 2012) * S
TIP = X(2026.62)                   # common arrow tip of the branch rows
RC = TIP + 4.0                     # left edge of the branch-name column

# ----------------------------------------------------------------------------- vertical layout (y grows downwards)
TOP = 1.5
yP = TOP + top_above(1)                                   # SAM / SAM 2 / SAM 3 above
yPa = max(yP + D21, TOP + top_above(2))                   # Panoptic FPN / AUNet above (2019)
yI = yPa + max(RP + G, top_above(1) + CL) + 1.0            # PolarMask above I, under the panoptic line
yW = yI + max(D21, bot_below(1) + CL)                     # PANet below I
ySe = yW + max(D21, top_above(1) + CL)                    # FCN / PANet above Se
yT = ySe + max(D21, top_above(1) + CL)                    # DETR above T
yRT = yT + max(D21, top_above(1) + CL)                    # Deformable DETR / Swin (below T) end before RT-DETR
yO = yRT + 13.6
yTw = yO + max(bot_below(1) + CL, 13.6)                   # FCOS below O
yC = yTw + max(top_above(1) + CL, D21)                    # "MobileNetV2, ShuffleNet" above C
yF = yC + max(D2, top_above(1) + CL)                      # DINOv2 above F
yA = yF + bot_below(2) + CL                               # Perception Encoder / DINOv3 below F
yR = yA + max(D2, bot_below(1) + CL)
YAX = yR + bot_below(1) + 1.2 + RY
YY = YAX + RY + 6.5                                      # yellow / large-model row below the axis
yCF = YY + 22.5
ySia = yCF + top_above(2) + CL + 1.2                           # SiamRPN / DaSiamRPN above Sia
yCS = ySia + max(bot_below(1) + CL, 15.0)                 # SiamRPN++ below Sia
yLT = yCS + bot_below(1) + G + top_above(1)               # DiMP below CS vs SPLT above LT
yTT = max(yLT + 16.0, YY + 50.5)
yV = yTT + D2
LEG_TOP = None                                            # set from the tracking labels (legend block)
H = 403.0

VYEARS = [1991, 1995, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011]
VS = (YAX - TOP - RY - 1.5) / len(VYEARS)                 # 2011 one pitch above the axis
VY = {yr: YAX - (len(VYEARS) - i) * VS for i, yr in enumerate(VYEARS)}

# ----------------------------------------------------------------------------- canvas
fig = plt.figure(figsize=(W / 72, H / 72))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")

BOX, SEGS, DOTS = [], [], []          # for the overlap checker


def txt(x, yc, s, color, fs=FS, font="r", ha="center", z=6, tag=None):
    """Text whose cap-height centre sits at yc (y grows downwards)."""
    base = yc + CAPR * fs / 2
    ax.text(x, base, s, fontproperties=FP[font], fontsize=fs, color=color, ha=ha, va="baseline", zorder=z)
    w = tw(s, font, fs)
    x0 = {"center": x - w / 2, "left": x, "right": x - w}[ha]
    desc = DSC * fs if any(c in s for c in "gjpqy(),;") else 0.02 * fs
    BOX.append((x0, base - ASC * fs, x0 + w, base + desc, tag or s))
    return x0, x0 + w


def lines(x, yc0, ss, color, fs=FS, font="r", ha="center", pitch=None):
    pitch = pitch or fs * 1.16
    for i, s in enumerate(ss):
        txt(x, yc0 + i * pitch, s, color, fs, font, ha)


# ----------------------------------------------------------------------------- palette (original hues, lower chroma)
def soften(hexc, ks=0.78, dl=0.0):
    r, g, b = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(h, min(1, l + dl), s * ks)
    return "#%02X%02X%02X" % tuple(round(v * 255) for v in (r, g, b))


ORIG_C = dict(seg=("#AB9AC0", "#54426A"), det=("#4BACC6", "#205867"), cls=("#F59D56", "#9C4A09"),
              trk=("#9DBB61", "#50632A"), lm=("#C05046", "#612621"), pre=("#FFC000", "#7F6000"))
KS = dict(seg=1.0, det=0.80, cls=0.72, trk=0.85, lm=0.80, pre=0.66)
C = {k: (soften(a, KS[k]), soften(b, min(1.0, KS[k] + 0.1))) for k, (a, b) in ORIG_C.items()}
ORIG_BG = dict(seg="#EEEAF2", det="#DBEEF3", cls="#FCEBDD", trk="#EBF1DF", lm="#F2DCDA", pre="#FFF2CC")
BG = {k: soften(v, 0.85) for k, v in ORIG_BG.items()}
BGA = 0.42                         # tint opacity (the original: 30 % of darker Office fills)
HL, HW = 6.6, 4.8                  # arrowhead length / width
AXC = "#1F1F1F"


def path(pts, color, arrow=True, lw=LW, z=3):
    pts = list(pts)
    if arrow:
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        bx, by = x2 - HL * ux, y2 - HL * uy
        ax.add_patch(Polygon([(x2, y2), (bx - HW / 2 * uy, by + HW / 2 * ux), (bx + HW / 2 * uy, by - HW / 2 * ux)],
                             closed=True, fc=color, ec="none", zorder=z))
        pts[-1] = (bx + 0.6 * ux, by + 0.6 * uy)
        SEGS.append(((bx, by - HW / 2), (x2, by + HW / 2), "head"))
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="butt", solid_joinstyle="miter", zorder=z)
    for a, b in zip(pts[:-1], pts[1:]):
        SEGS.append((a, b, "line"))


def dot(x, y, color, r=DR, z=4):
    ax.add_patch(Circle((x, y), r, fc=color, ec="none", zorder=z))
    DOTS.append((x, y, r))


def year_badge(x, y, yr):
    ax.add_patch(Circle((x, y), RY, fc="white", ec=AXC, lw=0.8, zorder=7))
    ax.text(x, y + CAPR * FY / 2, str(yr), fontproperties=FP["r"], fontsize=FY, color=AXC, ha="center",
            va="baseline", zorder=8)
    DOTS.append((x, y, RY + 0.5))


# ----------------------------------------------------------------------------- main axis (L shape)
XEND = X(2026) + RY + 15.0
ytop = max(0.6, VY[1991] - RY - 6.0)
ax.plot([XV, XV, XEND - 6], [ytop, YAX, YAX], color=AXC, lw=2.4, solid_joinstyle="miter", solid_capstyle="butt",
        zorder=5)
ax.add_patch(Polygon([(XEND, YAX), (XEND - 8.0, YAX - 4.0), (XEND - 8.0, YAX + 4.0)], fc=AXC, ec="none", zorder=5))
SEGS.append(((XEND - 8.0, YAX - 4.0), (XEND, YAX + 4.0), "head"))
for yr, y in VY.items():
    year_badge(XV, y, yr)
for yr in range(2012, 2027):
    year_badge(X(yr), YAX, yr)

# ----------------------------------------------------------------------------- pre-deep-learning era (yellow)
lc, nc = C["pre"]
path([(XV, ytop), (XY, ytop + 5), (XY, YY), (X(2015.3), YY)], lc)
PRE = {1991: ["Watershed"], 1995: ["MeanShift"],
       2004: ["Bag-of-Words", "Viola-Jones", "GrabCut"],
       2005: ["HOG Detector"],
       2006: ["Spatial Pyramid", "Matching (SPM)"],
       2008: ["Deformable", "Part-based", "Model (DPM)"]}
for yr, ss in PRE.items():
    y = VY[yr]
    dot(XY, y, nc)
    lines(XY - 5.0, y - (len(ss) - 1) * P / 2, ss, nc, ha="right", pitch=P)


def stack(yr, y, ss, kind, side, dx=0.0, ha="center"):
    """Node on row y at year yr with a label stack above or below it."""
    nc = C[kind][1]
    dot(X(yr), y, nc)
    if not ss:
        return
    if side == "above":
        y0 = y - AOFF - (len(ss) - 1) * P
    else:
        y0 = y + BOFF
    lines(X(yr) + dx, y0, ss, nc, ha=ha, pitch=P)


def rlabel(y_first, ss, kind, x=None, ha="left"):
    lines(RC if x is None else x, y_first, ss, C[kind][1], fs=BL, font="i", ha=ha, pitch=RP)


stack(2012, YY, ["CSK, TLD"], "pre", "below")

# ----------------------------------------------------------------------------- classification (orange)
lc = C["cls"][0]
XCR = X(2016.25)                   # riser of the attention and light-weight rows
path([(XV + 6, YAX), (XV + 9, yR), (TIP, yR)], lc)
path([(XCR, yR), (XCR, yC), (TIP, yC)], lc)
path([(XCR, yA), (TIP, yA)], lc)
path([(X(2021.6), yA), (X(2021.6), yF), (TIP, yF)], lc)
stack(2012, yR, ["AlexNet"], "cls", "above", dx=3)
stack(2014, yR, ["VGG"], "cls", "above")
stack(2015, yR, ["ResNet"], "cls", "above", dx=2)
stack(2016, yR, ["DenseNet"], "cls", "below")
stack(2018, yC, ["MobileNetV2, ShuffleNet"], "cls", "above", dx=8)
stack(2017, yA, ["Residual", "Attention", "Network (RAN)"], "cls", "above", dx=13)
stack(2018, yA, ["CBAM"], "cls", "below")
stack(2023, yF, ["DINOv2"], "cls", "above")
stack(2025, yF, ["Perception Encoder", "DINOv3"], "cls", "below", dx=-6)
rlabel(yC - RP / 2, ["Acceleration and Light-", "weighting Methods"], "cls")
rlabel(yF - RP / 2, ["Vision Foundation", "Encoders"], "cls")
rlabel(yA - RP / 2, ["Algorithms with", "Attention Mechanism"], "cls")
rlabel(yR - RP / 2, ["Representative", "CNN-based Methods"], "cls")

# ----------------------------------------------------------------------------- detection (blue)
lc = C["det"][0]
path([(X(2013.4), yR), (X(2013.4), yTw), (TIP, yTw)], lc)
path([(X(2015.55), yTw), (X(2015.55), yO), (TIP, yO)], lc)
path([(X(2019.4), yO), (X(2019.4), yT), (TIP, yT)], lc)
path([(X(2022.55), yT), (X(2022.55), yRT), (TIP, yRT)], lc)
stack(2014, yTw, ["R-CNN"], "det", "above", dx=-5)
stack(2015, yTw, ["Fast R-CNN", "Faster R-CNN"], "det", "below")
stack(2017, yTw, ["FPN"], "det", "above")
stack(2016, yO, ["YOLO", "SSD"], "det", "above", dx=-3)
stack(2017, yO, ["RetinaNet"], "det", "above", dx=9)
stack(2019, yO, ["FCOS"], "det", "below")
stack(2024, yO, ["YOLO-World"], "det", "below")
stack(2020, yT, ["DETR"], "det", "above")
stack(2021, yT, ["Deformable DETR", "Swin Transformer"], "det", "below")
stack(2023, yRT, ["RT-DETR"], "det", "above", dx=10)
stack(2025, yRT, ["RF-DETR"], "det", "above", dx=4)
rlabel(yT - RP / 2, ["Transformer-", "based Detector"], "det")
rlabel(yRT, ["Real-time DETR"], "det")
rlabel(yO, ["One-stage Detector"], "det")
rlabel(yTw, ["Two-stage Detector"], "det")

# ----------------------------------------------------------------------------- segmentation (purple)
lc = C["seg"][0]
XS = X(2014.45)
path([(XS, yTw), (XS, yI), (TIP, yI)], lc)
path([(XS, yW), (TIP, yW)], lc)
path([(XS, ySe), (TIP, ySe)], lc)
path([(X(2018.45), yI), (X(2018.45), yPa), (TIP, yPa)], lc)
path([(X(2021.6), yPa), (X(2021.6), yP), (TIP, yP)], lc)
stack(2017, yI, ["Mask R-CNN"], "seg", "above", dx=-5)
stack(2018, yI, ["PANet"], "seg", "below")
stack(2020, yI, ["PolarMask"], "seg", "above")
stack(2019, yPa, ["Panoptic FPN", "AUNet"], "seg", "above")
stack(2023, yP, ["SAM"], "seg", "above")
stack(2024, yP, ["SAM 2"], "seg", "below")
stack(2025, yP, ["SAM 3"], "seg", "above")
stack(2015, yW, ["BoxSup"], "seg", "above", dx=6)
stack(2015, ySe, ["U-Net"], "seg", "below", dx=2)
stack(2016, ySe, ["FCN"], "seg", "above")
stack(2017, ySe, ["PSPNet", "DeepLab"], "seg", "below")
stack(2018, ySe, ["PANet"], "seg", "above")
rlabel(yP - RP / 2, ["Promptable", "Segmentation"], "seg")
rlabel(yPa, ["Panoptic Segmentation"], "seg")
rlabel(yI, ["Instance Segmentation"], "seg")
rlabel(yW - RP / 2, ["Weakly Supervised", "Semantic Segmentation"], "seg")
rlabel(ySe, ["Semantic Segmentation"], "seg")

# ----------------------------------------------------------------------------- era of large models (red)
lc, nc = C["lm"]
path([(X(2020.5), YAX), (X(2020.5), YY), (TIP, YY)], lc)
stack(2021, YY, ["CLIP"], "lm", "below")
stack(2023, YY, ["BLIP-2, GPT-4V", "LLaVA, Kosmos-2", "Grounding DINO"], "lm", "below", dx=-2)
stack(2024, YY, [], "lm", "below")
lines(X(2024) + 4, YY + BOFF + 3 * P, ["LLaVA-OneVision", "Osprey, Molmo"], nc, pitch=P)
stack(2025, YY, [], "lm", "below")
lines(X(2025) + 7, YY + BOFF, ["Gemini 2.5", "Qwen3-VL"], nc, pitch=P)

# ----------------------------------------------------------------------------- tracking (green)
lc, tc = C["trk"]
path([(X(2014.0), YY), (X(2014.0), yCF), (X(2017.6), yCF)], lc)
path([(X(2015.5), yCF), (X(2015.5), ySia), (X(2021.0), ySia)], lc)
path([(X(2017.5), ySia), (X(2017.5), yCS), (X(2019.4), yCS)], lc)
path([(X(2018.6), yCS), (X(2018.6), yLT), (X(2021.0), yLT)], lc)
path([(X(2020.8), yLT), (X(2020.8), yTT), (TIP, yTT)], lc)
path([(X(2023.4), yTT), (X(2023.4), yV), (TIP, yV)], lc)
stack(2015, yCF, ["DeepSRDCF", "KCF"], "trk", "above", dx=4)
stack(2017, yCF, ["ECO"], "trk", "above")
stack(2016, ySia, ["SiamFC"], "trk", "above", dx=5)
stack(2018, ySia, ["SiamRPN", "DaSiamRPN"], "trk", "above")
stack(2019, ySia, ["SiamRPN++"], "trk", "below")
stack(2020, ySia, ["SiamFC++"], "trk", "above")
stack(2018, yCS, ["ATOM"], "trk", "below", dx=-3)
stack(2019, yCS, ["DiMP"], "trk", "below", dx=4)
stack(2019, yLT, ["SPLT"], "trk", "above", dx=3)
stack(2020, yLT, ["Siam R-CNN", "GlobalTrack"], "trk", "below", dx=-8)
stack(2021, yTT, ["TransT"], "trk", "below", dx=3)
stack(2022, yTT, ["MixFormer", "OSTrack"], "trk", "above")
stack(2024, yTT, ["LoRAT"], "trk", "below", dx=2)
stack(2024, yV, ["SAMURAI"], "trk", "below")
stack(2026, yV, ["DTPTrack"], "trk", "above", dx=-4)
lines(X(2014.0) - 5, yCF - RP / 2, ["Correlation", "Filtering Trackers", "with Deep Features"], tc, BL, "i", "right", RP)
lines(X(2015.5) - 5, ySia, ["Siamese Neural", "Network Trackers"], tc, BL, "i", "right", RP)
lines(X(2017.5) - 9, yCS + RP, ["Hybrid CF–Siamese", "Trackers"], tc, BL, "i", "right", RP)
lines(X(2018.6) - 5, yLT + 0.7 * RP, ["Long-term", "Tracking Methods"], tc, BL, "i", "right", RP)
rlabel(yTT - RP / 2, ["Transformer-", "based Trackers"], "trk")
rlabel(yV - RP / 2, ["SAM 2-based /", "Video-level Trackers"], "trk")

# ----------------------------------------------------------------------------- region titles (large italics)
lines(XY / 2 - 1, VY[2010] - 4.0, ["Algorithms in", "Pre-Deep", "Learning Era"], C["pre"][1], TE, "i", "center", 12.0)
txt(X(2023.2), (yI + yW) / 2, "Segmentation", C["seg"][1], TF, "i")
txt(X(2021.6), (yO + yTw) / 2 + 1.0, "Detection", C["det"][1], TF, "i")
txt(X(2022.0), (yA + yR) / 2, "Classification and Recognition", C["cls"][1], TF, "i")
lines((X(2026.4) + W) / 2, YY + 11, ["Algorithms in", "the Era of", "Large Models"], C["lm"][1], TE, "i", "center", 12.0)
txt(X(2024.6), (yLT + yTT) / 2 - 4, "Tracking", C["trk"][1], TF, "i")


# ----------------------------------------------------------------------------- soft background regions
def blob(pts, color, alpha=BGA, z=0):
    """Closed Catmull-Rom spline through pts, drawn as cubic Beziers."""
    n = len(pts)
    verts, codes = [pts[0]], [Path.MOVETO]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        verts += [c1, c2, p2]; codes += [Path.CURVE4] * 3
    ax.add_patch(PathPatch(Path(verts, codes), fc=color, ec="none", alpha=alpha, zorder=z))


E = W - 2.0
xs0 = XS - 18
blob([(4, 30), (30, 1), (95, 1), (XV + 18, 22), (XV + 12, 120), (XV + 14, YAX - 70), (XV + 14, YAX - 18),
      (X2012 + 10, YAX + 2), (X(2015.5), YY - 4), (X(2015.6), YY + 12), (X(2014.0), YY + 24), (XV, YY + 26),
      (40, YY + 10), (6, YAX - 60), (4, 160)], BG["pre"])
blob([(xs0, yP - 6), (X(2016), 1.5), (X(2021), 1.5), (E - 30, 1.5), (E, 12), (E, ySe + 6), (E - 40, ySe + 14),
      (X(2021), ySe + 12), (X(2018.6), ySe + bot_below(2) + 2), (X(2016), ySe + bot_below(2) + 4),
      (xs0 + 6, ySe + 14), (xs0 - 2, yW)], BG["seg"])
blob([(X(2013.0), yTw - 8), (X(2014.0), yO + 4), (X(2016.2), yO - 12), (X(2019.0), yT - 4), (X(2021), yT - 14),
      (E - 30, yT - 13), (E, yT), (E, yTw + 6), (E - 40, yTw + 13), (X(2021), yTw + 12),
      (X(2017.3), yTw + bot_below(2) + 3), (X(2014.6), yTw + bot_below(2) + 3), (X(2013.0), yTw + 12)], BG["det"])
blob([(XV + 6, yR + 2), (X2012 - 2, yR - 13), (X(2015), yC - 6), (X(2017.5), yC - top_above(2) - 2),
      (X(2021), yC - 10), (E - 30, yC - 12), (E, yC), (E, yR + 4), (E - 40, yR + 12), (X(2019), yR + 12),
      (X(2016), yR + bot_below(1) + 2), (X2012, yR + 12)], BG["cls"])
blob([(X(2020.1), YY - 6), (X(2022), YY - 8), (E - 40, YY - 8), (E, YY + 6), (E, YY + 46), (E - 30, YY + 58),
      (X(2024.5), YY + bot_below(3) + 3), (X(2023.6), YY + bot_below(5) + 3), (X(2022), YY + bot_below(5) + 2),
      (X(2020.6), YY + 22)], BG["lm"])
blob([(X(2014.0), YY + 4), (X(2016), YY + 6), (X(2019), YY + 14), (X(2021.6), YY + 30), (X(2022.3), YY + 58),
      (X(2023.6), YY + bot_below(5) + 5), (E - 34, YY + 64), (E, YY + 76), (E, H - 6), (E - 40, H - 1),
      (X(2021), H - 1), (X(2018.5), H - 2), (X(2016.7), yLT + 4), (X(2014.6), ySia + 14), (X(2012.6), yCF + 4)],
     BG["trk"])

# ----------------------------------------------------------------------------- legend (bottom left)
GRAY, DESC = "#8C8C8C", "#6B6B6B"
LFS, LP = 7.0, 8.0                       # legend type (sentence case; descriptions regular grey)
B2X = 76.0
B3X = B2X + 8.0
_above = [b_[3] for b_ in BOX if b_[3] > YY + 30 and b_[0] < B2X + tw("Advances across four", "r", LFS)]
L0 = H - 2.0 - DSC * LFS - CAPR * LFS / 2 - 10.3 * LP      # last legend line ends 2 pt above the bottom
print("legend: L0 %.1f, labels above end at %.1f" % (L0, max(_above)))


def bez(p0, p1, p2, p3, color, lw=1.1, ls="-", z=3):
    pp = Path([p0, p1, p2, p3], [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4])
    ax.add_patch(PathPatch(pp, fc="none", ec=color, lw=lw, ls=ls, capstyle="round", zorder=z))


def head(tip, u, L, Wd, color, z=3):
    n = (u[0] ** 2 + u[1] ** 2) ** .5; ux, uy = u[0] / n, u[1] / n
    b = (tip[0] - L * ux, tip[1] - L * uy)
    ax.add_patch(Polygon([tip, (b[0] - Wd / 2 * uy, b[1] + Wd / 2 * ux), (b[0] + Wd / 2 * uy, b[1] - Wd / 2 * ux)],
                         fc=color, ec="none", zorder=z))
    return b, (ux, uy)


def curved_arrow(p0, p1, tip, u, color, L=5.0, Wd=4.2, lw=1.1, ls="-"):
    b, (ux, uy) = head(tip, u, L, Wd, color)
    bez(p0, p1, (b[0] - 3 * ux, b[1] - 3 * uy), (b[0] + 0.4 * ux, b[1] + 0.4 * uy), color, lw, ls)


lines(4, L0, ["Algorithms in pre-deep", "learning era"], C["pre"][1], LFS, "r", "left", LP)
lines(4, L0 + 2.1 * LP, ["Handcrafted features", "and classic methods"], DESC, LFS, "r", "left", LP)
curved_arrow((4 + tw("and classic methods", "r", LFS) - 10, L0 + 3.8 * LP), (66, L0 + 4.3 * LP),
             (B2X - 3, L0 + 4.5 * LP), (1, 0.2), GRAY)
lines(B2X, L0 + 4.5 * LP, ["Algorithms in deep", "learning era"], "#262626", LFS, "r", "left", LP)
lines(B2X, L0 + 6.6 * LP, ["Advances across four", "fundamental tasks"], DESC, LFS, "r", "left", LP)
FX, FY_ = B2X - 5.0, L0 + 6.3 * LP     # fan point of the four deep-learning tasks
DOTL = (0, (1.0, 1.3))
lines(4, L0 + 4.6 * LP, ["Classification and", "Recognition"], C["cls"][1], LFS, "i", "left", LP)
txt(4, L0 + 6.75 * LP, "Detection", C["det"][1], LFS, "i", "left")
txt(4, L0 + 7.9 * LP, "Segmentation", C["seg"][1], LFS, "i", "left")
txt(4, L0 + 9.05 * LP, "Tracking", C["trk"][1], LFS, "i", "left")
def x_end(s_): return 4 + tw(s_, "i", LFS) + 3
curved_arrow((x_end("Recognition"), L0 + 5.6 * LP), (60, L0 + 5.6 * LP), (FX, FY_), (1, 0.35), C["cls"][1], 4.2, 3.8, 1.0, DOTL)
curved_arrow((x_end("Detection"), L0 + 6.75 * LP), (56, L0 + 6.75 * LP), (FX, FY_), (1, -0.15), C["det"][1], 4.2, 3.8, 1.0, DOTL)
curved_arrow((x_end("Segmentation"), L0 + 7.9 * LP), (64, L0 + 7.9 * LP), (FX, FY_), (0.7, -0.7), C["seg"][1], 4.2, 3.8, 1.0, DOTL)
curved_arrow((x_end("Tracking"), L0 + 9.05 * LP), (68, L0 + 9.3 * LP), (FX, FY_), (0.3, -0.95), C["trk"][1], 4.2, 3.8, 1.0, DOTL)
curved_arrow((B2X + 1, L0 + 8.25 * LP), (B2X + 1, L0 + 9.2 * LP), (B3X - 2, L0 + 9.4 * LP), (1, 0.1), GRAY)
LM3 = ["Algorithms in the era", "of large models"]
lines(B3X, L0 + 9.3 * LP, LM3, C["lm"][1], LFS, "r", "left", LP)
lines(B3X + max(tw(t_, "r", LFS) for t_ in LM3) + 8, L0 + 9.3 * LP, ["Integrate tasks within", "unified frameworks"],
      DESC, LFS, "r", "left", LP)

fig.savefig(OUT)
if PNG:
    fig.savefig(PNG, dpi=200)
print("wrote %s  (%.2f x %.2f in), year step %.1f pt" % (OUT, W / 72, H / 72, S))

# ----------------------------------------------------------------------------- overlap checker
if CHECK:
    print("rows: P %.1f Pa %.1f I %.1f W %.1f Se %.1f T %.1f RT %.1f O %.1f Tw %.1f C %.1f F %.1f A %.1f R %.1f "
          "AX %.1f YY %.1f CF %.1f Sia %.1f CS %.1f LT %.1f TT %.1f V %.1f H %.1f"
          % (yP, yPa, yI, yW, ySe, yT, yRT, yO, yTw, yC, yF, yA, yR, YAX, YY, yCF, ySia, yCS, yLT, yTT, yV, H))

    def inter(a, b, m=0.0):
        return a[0] < b[2] - m and b[0] < a[2] - m and a[1] < b[3] - m and b[1] < a[3] - m
    bad = 0
    for i in range(len(BOX)):
        for j in range(i + 1, len(BOX)):
            a, b = BOX[i], BOX[j]
            if inter((a[0] - 0.8, a[1] - 0.5, a[2] + 0.8, a[3] + 0.5), b):
                print("TEXT/TEXT %-22s %-22s" % (a[4], b[4])); bad += 1
    for b in BOX:
        x0, y0, x1, y1, s = b
        for (pa, pb, kind) in SEGS:
            if kind == "head":
                hb = (min(pa[0], pb[0]), min(pa[1], pb[1]), max(pa[0], pb[0]), max(pa[1], pb[1]))
                if inter((x0, y0, x1, y1), hb):
                    print("TEXT/HEAD %-22s" % s); bad += 1
                continue
            lx0, lx1 = sorted((pa[0], pb[0])); ly0, ly1 = sorted((pa[1], pb[1]))
            pad = LW / 2 + 0.6
            if inter((x0, y0, x1, y1), (lx0 - pad, ly0 - pad, lx1 + pad, ly1 + pad)):
                print("TEXT/LINE %-22s line %s-%s" % (s, tuple(round(v) for v in pa), tuple(round(v) for v in pb))); bad += 1
        for (cx, cy, r) in DOTS:
            nx, ny = min(max(cx, x0), x1), min(max(cy, y0), y1)
            if (nx - cx) ** 2 + (ny - cy) ** 2 < (r + 0.5) ** 2:
                print("TEXT/DOT  %-22s dot %d,%d" % (s, cx, cy)); bad += 1
        if x0 < 1 or x1 > W - 1 or y0 < 0.5 or y1 > H - 0.5:
            print("CLIP      %-22s %.1f %.1f %.1f %.1f" % (s, x0, y0, x1, y1)); bad += 1
    print("issues:", bad)
