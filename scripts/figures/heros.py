"""TeX Gyre Heros for the matplotlib figures, the same face as the figures drawn in TikZ.

matplotlib embeds only TrueType outlines cleanly (pdf.fonttype 42), while the TeX Live OTFs are CFF, so on first use
the OTFs found by `kpsewhich` are converted once with fontTools (cubic -> quadratic) into scripts/figures/fonts/*.ttf
(not committed; TeX Gyre Heros is distributed with TeX Live under the GUST Font License).
Requirements: a TeX Live installation that provides texgyreheros-regular.otf / -italic.otf, and fontTools.
Usage: import heros; heros.use()  -> sets font.family to TeX Gyre Heros."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "fonts")
STYLES = ("regular", "italic")


def _otf_to_ttf(src, dst):
    from fontTools.ttLib import TTFont, newTable
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    f = TTFont(src)
    order = f.getGlyphOrder()
    gs = f.getGlyphSet()
    f["loca"] = newTable("loca")
    f["glyf"] = glyf = newTable("glyf")
    glyf.glyphOrder, glyf.glyphs = order, {}
    for g in order:
        pen = TTGlyphPen(gs)
        gs[g].draw(Cu2QuPen(pen, 1.0, reverse_direction=True))
        glyf[g] = pen.glyph()
    del f["CFF "]
    if "VORG" in f:
        del f["VORG"]
    glyf.compile(f)
    for g in order:
        w, _ = f["hmtx"][g]
        f["hmtx"][g] = (w, getattr(glyf[g], "xMin", 0))
    f["maxp"] = maxp = newTable("maxp")
    maxp.tableVersion = 0x00010000
    for k in ("maxZones",):
        setattr(maxp, k, 1)
    for k in ("maxTwilightPoints", "maxStorage", "maxFunctionDefs", "maxInstructionDefs", "maxStackElements",
              "maxSizeOfInstructions", "maxComponentElements"):
        setattr(maxp, k, 0)
    maxp.compile(f)
    post = f["post"]
    post.formatType, post.extraNames, post.mapping, post.glyphOrder = 2.0, [], {}, order
    f.sfntVersion = "\000\001\000\000"
    f.save(dst)


def use():
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    os.makedirs(DIR, exist_ok=True)
    for s in STYLES:
        dst = os.path.join(DIR, "texgyreheros-%s.ttf" % s)
        if not os.path.exists(dst):
            src = subprocess.run(["kpsewhich", "texgyreheros-%s.otf" % s], capture_output=True, text=True).stdout.strip()
            _otf_to_ttf(src, dst)
        fm.fontManager.addfont(dst)
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["TeX Gyre Heros"], "pdf.fonttype": 42})
