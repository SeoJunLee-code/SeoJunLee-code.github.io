# -*- coding: utf-8 -*-
"""Letter outlines for the block wall: prints the AEVORIN, BEYOND and EXISTS values used in assets/js/wall.js.
Run from the site root with the two fonts in tools/fontsrc/ (see README):  python3 tools/letters.py"""
import json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen


def word(name, axes, text, spacing=0):
    f = instantiateVariableFont(TTFont(f"tools/fontsrc/{name}.ttf"), axes)
    glyphs, cmap, k, x, out = f.getGlyphSet(), f.getBestCmap(), 1000 / f["head"].unitsPerEm, 0, []
    for ch in text:
        n = cmap[ord(ch)]
        w = glyphs[n].width * k
        if ch != " ":
            pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
            glyphs[n].draw(TransformPen(pen, (k, 0, 0, -k, 0, 0)))
            out.append([pen.getCommands(), round(x), round(w)])
        x += w + spacing
    return json.dumps({"w": round(x - spacing), "g": out}, separators=(",", ":"))


if __name__ == "__main__":
    print("AEVORIN =", word("Anybody", {"wght": 900, "wdth": 150}, "AEVORIN"))
    print("BEYOND =", word("WantedSansVariable", {"wght": 1000}, "Beyond What", -40))
    print("EXISTS =", word("WantedSansVariable", {"wght": 1000}, "Exists.", -40))
