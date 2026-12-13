"""Glow spec helpers (copied from runs/2026-11-29/build_specs.py)."""
import json, os
OUT = os.path.expanduser("~/media/engine/specs")

def T(text, y=400, size=80, c=None, at=0, **kw):
    e = {"k": "text", "text": text, "x": 540, "y": y, "size": size, "at": at}
    if c: e["c"] = c
    e.update(kw); return e
def CAPS(text, y=330, at=0, size=26, **kw):
    e = {"k": "caps", "text": text, "x": 540, "y": y, "at": at, "size": size}; e.update(kw); return e
def CNT(to, frm=0, at=0.3, dur=1.4, prefix="£", suffix="", y=480, size=150, dec=0, c=None, label=None, **kw):
    e = {"k": "counter", "x": 540, "y": y, "size": size, "at": at, "prefix": prefix, "suffix": suffix, "dec": dec,
         "maxw": 900, "from": frm, "to": to, "dur": dur}
    if c: e["c"] = c
    if label: e["label"] = label
    e.update(kw); return e
def PILL(text, y=1000, at=0, inv=False, **kw):
    e = {"k": "pill", "text": text, "x": 540, "y": y, "at": at, "inv": inv, "size": 26}; e.update(kw); return e
def FIG(x=540, y=1200, s=1.0, pose="stand", at=0, **kw):
    e = {"k": "fig", "x": x, "y": y, "s": s, "pose": pose, "at": at}; e.update(kw); return e
def CROWD(n=5, hero=2, y=1180, s=0.7, x0=160, x1=920, at=0, **kw):
    e = {"k": "crowd", "n": n, "x0": x0, "x1": x1, "y": y, "s": s, "hero": hero, "at": at}; e.update(kw); return e
def ICON(kind, x=540, y=850, s=2.4, at=0, c=None, pop=True, **kw):
    e = {"k": "icon", "kind": kind, "x": x, "y": y, "s": s, "pop": pop, "at": at}
    if c: e["c"] = c
    e.update(kw); return e
def BOX(lines, y=520, w=860, h=240, at=0):
    return {"k": "box", "lines": lines, "y": y, "w": w, "h": h, "at": at}
def BARS(items, y=1150, h=560, w=230, gap=120, at=0):
    return {"k": "bars", "items": items, "y": y, "h": h, "w": w, "gap": gap, "at": at}
def BAR(label, value, at=0.3, c=None, prefix="£", suffix="", dec=0, sub=None):
    b = {"label": label, "value": value, "at": at, "dur": 1.4, "prefix": prefix, "suffix": suffix, "dec": dec}
    if c: b["c"] = c
    if sub: b["sub"] = sub
    return b
def CARDS(items, y=680, w=240, gap=30, at=0):
    return {"k": "cards", "y": y, "w": w, "gap": gap, "at": at, "items": items}
def CARD(icon, label, at=0.3, lit=True, mark=None):
    c = {"icon": icon, "label": label, "at": at, "lit": lit}
    if mark: c["mark"] = mark
    return c
def GRID(rows, cols, n, at=0.3, dur=3.0, y=860, cell=90, mark="check", label=None, mc="gold"):
    g = {"k": "grid", "rows": rows, "cols": cols, "fill": [[at, n, dur]], "y": y, "cell": cell, "mark": mark, "at": 0, "solid": False, "mc": mc}
    if label: g["label"] = label
    return g
def CURVE(ys, at=0.3, dur=3.0, box=(130, 560, 950, 1160), xlabels=None, c=None, head=True, fill=True):
    e = {"k": "curve", "ys": ys, "at": at, "dur": dur, "box": list(box), "head": head, "fill": fill}
    if xlabels: e["xlabels"] = xlabels
    if c: e["c"] = c
    return e
def COINS(at=0.6, n=14, dur=2.4, y0=700, y1=1180): return {"k": "coins", "at": at, "n": n, "dur": dur, "y0": y0, "y1": y1}
def LINE(y=1180, at=0): return {"k": "line", "y": y, "at": at}
def STAIRS(n=9, at=0.3, dur=4.5, s=0.6, y0=1290): return {"k": "stairs", "n": n, "x0": 120, "y0": y0, "w": 92, "h": 72, "at": 0, "climb": {"at": at, "dur": dur}, "s": s}
def DIV(): return {"k": "divider", "x": 540, "y0": 420, "y1": 1260, "at": 0}

def S(lines, els, **kw):
    s = {"type": "glow", "lines": lines, "els": els}; s.update(kw); return s
SP = [[540, 80]]
def Q(text, caps_text):  # closing question scene
    return S([text], [ICON("question", y=600, s=2.6, c="gold"), CAPS(caps_text, y=860, at=0.6), FIG(y=1220, pose="shrug", ring=True)],
             spots=SP, footnote=True)

def spec(code, name, title, footnote, thumb, scenes):
    d = {"slug": f"TheMoneyWhatIfs_{code}_{name}", "title": title, "style": "glow", "voice": "af_heart", "speed": 0.92,
         "footnote": footnote, "thumbnail": thumb, "scenes": scenes}
    json.dump(d, open(f"{OUT}/{code}_{name}.json", "w"), indent=1, ensure_ascii=False)
    words = sum(len(" ".join(s["lines"]).split()) for s in scenes)
    kinds = {e["k"] for s in scenes for e in s["els"]}
    print(code, name, "scenes", len(scenes), "words", words, "kinds", len(kinds))

