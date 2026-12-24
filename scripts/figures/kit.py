# 高度編の図で使う並べ方：横の流れ row、輪 ring、枠つきの区画 panel
import math


def row(f, x, y, items, w, h, gap=24, kinds=None, arrow=True, size=13, cls=""):
    """横に並べた箱と矢印。items は文字列か (題, 小さな説明)"""
    for i, it in enumerate(items):
        t, sub = it if isinstance(it, tuple) else (it, None)
        X = x + i * (w + gap)
        f.box(X, y, w, h, t, (kinds or {}).get(i, "bx"), size=size, cls=cls, sub=sub)
        if arrow and i < len(items) - 1:
            f.arrow(X + w + 2, y + h / 2, X + w + gap - 3, y + h / 2)
    return f


def edge(cx, cy, w, h, tx, ty, pad=4):
    """箱（中心 cx,cy）の縁のうち、(tx,ty) に向いた点"""
    dx, dy = tx - cx, ty - cy
    s = min((w / 2 + pad) / abs(dx) if dx else 9e9, (h / 2 + pad) / abs(dy) if dy else 9e9)
    return cx + dx * s, cy + dy * s


def link(f, a, b, w, h, label=None, **k):
    """中心が a, b の同じ大きさの箱どうしを矢印でつなぐ"""
    x1, y1 = edge(*a, w, h, *b)
    x2, y2 = edge(*b, w, h, *a)
    return f.arrow(x1, y1, x2, y2, label, **k)


def ring(f, cx, cy, rx, ry, items, w=130, h=44, kinds=None, size=13):
    """輪に並べた箱。上から時計回り"""
    n = len(items)
    p = [(cx + rx * math.sin(2 * math.pi * i / n), cy - ry * math.cos(2 * math.pi * i / n)) for i in range(n)]
    for i in range(n):
        link(f, p[i], p[(i + 1) % n], w, h)
    for i, it in enumerate(items):
        t, sub = it if isinstance(it, tuple) else (it, None)
        f.cbox(*p[i], w, h, t, (kinds or {}).get(i, "bx"), size=size, sub=sub)
    return p


def panel(f, x, y, w, h, title, kind="nf", cls="b"):
    f.rect(x, y, w, h, kind, 10)
    f.text(x + w / 2, y + 18, title, cls)
    return f
