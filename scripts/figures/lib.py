# 図版を SVG で描くための小さな道具。色はクラスで指定し、globals.css の .fig-svg が決める。
#   箱 bx（灰）/ ac（緑・強調）/ wn（琥珀・注意）/ ng（赤）/ pl（白）/ nf（枠のみ）
#   線 ln（＋ d 破線、gr 緑、am 琥珀、rd 赤、mu 細い灰）
#   文字 s（小・灰）、b（太）、m（等幅）、g（緑太）、r（赤太）
# 使い方：python scripts/figures/build.py  → content/figures/*.svg と本文への <Fig> 挿入
import math, os, re
from xml.sax.saxutils import escape

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "content", "figures")
LESSONS = os.path.join(ROOT, "content", "lessons")


def tw(s, size=14):
    """文字列のおおよその幅（px）"""
    return sum(size if ord(c) > 0x2000 else size * 0.58 for c in s)


class Fig:
    def __init__(self, name, w, h):
        self.name, self.w, self.h, self.el = name, w, h, []

    # ---- 基本 ----
    def text(self, x, y, s, cls="", size=None, anchor="middle", lh=None):
        lines = str(s).split("\n")
        fsz = size or (12 if "s" in cls.split() else 14)
        for l in lines:
            wd = tw(l, fsz)
            left = x - (wd / 2 if anchor == "middle" else (wd if anchor == "end" else 0))
            if left < -2 or left + wd > self.w + 2:
                print(f"△ {self.name}: 「{l}」が図の外にはみ出す（{left:.0f}〜{left + wd:.0f} / 幅{self.w}）")
        size_attr = f' style="font-size:{size}px"' if size else ""
        fs = size or (12 if "s" in cls.split() else 14)
        lh = lh or fs * 1.3
        y0 = y - (len(lines) - 1) * lh / 2
        c = f' class="{cls}"' if cls else ""
        for i, l in enumerate(lines):
            self.el.append(
                f'<text x="{x:.1f}" y="{y0 + i * lh:.1f}" text-anchor="{anchor}" dominant-baseline="central"{c}{size_attr}>{escape(l)}</text>'
            )
        return self

    def rect(self, x, y, w, h, kind="bx", rx=6):
        self.el.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" class="{kind}"/>')
        return self

    def box(self, x, y, w, h, s="", kind="bx", cls="", size=None, rx=6, sub=None):
        """左上 (x,y)・幅 w・高さ h の箱。s を中央に書く。sub は下に小さく添える"""
        self.rect(x, y, w, h, kind, rx)
        if sub:
            self.text(x + w / 2, y + h / 2 - 8, s, cls, size)
            self.text(x + w / 2, y + h / 2 + 11, sub, "s")
        elif s != "":
            self.text(x + w / 2, y + h / 2, s, cls, size)
        return self

    def cbox(self, cx, cy, w, h, s="", kind="bx", **k):
        return self.box(cx - w / 2, cy - h / 2, w, h, s, kind, **k)

    def circle(self, cx, cy, r, s="", kind="bx", cls="", size=None):
        self.el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" class="{kind}"/>')
        if s != "":
            self.text(cx, cy, s, cls, size)
        return self

    def ellipse(self, cx, cy, rx, ry, kind="bx", opacity=None):
        o = f' fill-opacity="{opacity}"' if opacity else ""
        self.el.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx}" ry="{ry}" class="{kind}"{o}/>')
        return self

    def line(self, x1, y1, x2, y2, cls="ln"):
        self.el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"/>')
        return self

    def poly(self, pts, cls="ln", closed=False):
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        tag = "polygon" if closed else "polyline"
        self.el.append(f'<{tag} points="{d}" class="{cls}"/>')
        return self

    def path(self, d, cls="ln"):
        self.el.append(f'<path d="{d}" class="{cls}"/>')
        return self

    def head(self, x, y, ang, cls="", size=9):
        a1, a2 = ang + math.radians(155), ang - math.radians(155)
        pts = [(x, y), (x + size * math.cos(a1), y + size * math.sin(a1)), (x + size * math.cos(a2), y + size * math.sin(a2))]
        self.poly(pts, ("hd " + cls).strip(), closed=True)
        return self

    def arrow(self, x1, y1, x2, y2, label=None, cls="", both=False, lpos=0.5, loff=(0, -11), lcls="s"):
        """矢印。cls は線の色（"", "d", "gr", "am", "rd"）"""
        self.line(x1, y1, x2, y2, ("ln " + cls).strip())
        col = next((c for c in cls.split() if c in ("gr", "am", "rd")), "")
        self.head(x2, y2, math.atan2(y2 - y1, x2 - x1), col)
        if both:
            self.head(x1, y1, math.atan2(y1 - y2, x1 - x2), col)
        if label:
            self.text(x1 + (x2 - x1) * lpos + loff[0], y1 + (y2 - y1) * lpos + loff[1], label, lcls)
        return self

    def parrow(self, pts, label=None, cls="", lpt=None, lcls="s"):
        """折れ線の矢印。label は lpt=(x,y) に書く"""
        self.poly(pts, ("ln " + cls).strip())
        col = next((c for c in cls.split() if c in ("gr", "am", "rd")), "")
        (xa, ya), (xb, yb) = pts[-2], pts[-1]
        self.head(xb, yb, math.atan2(yb - ya, xb - xa), col)
        if label and lpt:
            self.text(lpt[0], lpt[1], label, lcls)
        return self

    def curve(self, x1, y1, cx, cy, x2, y2, label=None, cls="", lpt=None, arrow=True, lcls="s"):
        """2次ベジェの矢印（ループや戻りの線）"""
        self.path(f"M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}", ("ln " + cls).strip())
        if arrow:
            col = next((c for c in cls.split() if c in ("gr", "am", "rd")), "")
            self.head(x2, y2, math.atan2(y2 - cy, x2 - cx), col)
        if label and lpt:
            self.text(lpt[0], lpt[1], label, lcls)
        return self

    def raw(self, s):
        self.el.append(s)
        return self

    # ---- 複合 ----
    def cells(self, x, y, vals, cw=40, ch=34, kinds=None, cls="m", idx=None, idx_cls="s", size=None):
        """横に並んだマス（配列）。kinds で個別の色、idx で上に添字"""
        for i, v in enumerate(vals):
            k = (kinds or {}).get(i, "pl")
            self.box(x + i * cw, y, cw, ch, v, k, cls=cls, rx=0, size=size)
            if idx is not None:
                self.text(x + i * cw + cw / 2, y - 11, idx[i] if isinstance(idx, (list, tuple)) else str(i + idx), idx_cls)
        return self

    def table(self, x, y, rows, widths, rh=30, head=True, kinds=None, cls=""):
        """表。rows[0] を見出し（ac）にする。kinds[(r,c)] で個別の色"""
        for r, row in enumerate(rows):
            cx = x
            for c, v in enumerate(row):
                k = (kinds or {}).get((r, c), "ac" if (head and r == 0) else "pl")
                self.box(cx, y + r * rh, widths[c], rh, v, k, cls=("b" if head and r == 0 else cls), rx=0)
                cx += widths[c]
        return self

    def axes(self, x0, y0, w, h, xl="", yl=""):
        """左下 (x0,y0) から幅 w・高さ h の座標軸"""
        self.arrow(x0, y0, x0 + w, y0)
        self.arrow(x0, y0, x0, y0 - h)
        if xl:
            self.text(x0 + w, y0 + 18, xl, "s", anchor="end")
        if yl:
            self.text(x0 + 6, y0 - h + 2, yl, "s", anchor="start")
        return self

    def svg(self):
        body = "\n".join(self.el)
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" style="max-width:{self.w}px">\n{body}\n</svg>\n'

    def save(self):
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, self.name + ".svg"), "w", encoding="utf8", newline="\n") as f:
            f.write(self.svg())
        return self


def place(slug, heading, name, title, note=None, at="end"):
    """本文の「## ■ heading」の節に <Fig> を入れる。at="end" は節の最後、"start" は見出しの直後。すでにあれば何もしない"""
    p = os.path.join(LESSONS, slug + ".mdx")
    s = open(p, encoding="utf8").read()
    if f'<Fig name="{name}"' in s:
        return
    tag = f'<Fig name="{name}" title="{title}"' + (f' note="{note}"' if note else "") + " />"
    lines = s.split("\n")
    hi = next((i for i, l in enumerate(lines) if l.startswith("## ") and heading in l), None)
    if hi is None:
        raise SystemExit(f"{slug}: 見出し「{heading}」が見つからない")
    if at == "start":
        pos = hi + 1
    else:
        pos = next((i for i in range(hi + 1, len(lines)) if lines[i].startswith("## ") or lines[i].startswith("<Summary")), len(lines))
        while pos > hi + 1 and lines[pos - 1].strip() == "":
            pos -= 1
    lines[pos:pos] = ["", tag, ""] if at == "end" else ["", tag]
    s = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
    open(p, "w", encoding="utf8", newline="\n").write(s)
