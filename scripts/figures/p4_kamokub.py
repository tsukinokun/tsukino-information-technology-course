# 第4部 科目B（擬似言語・アルゴリズム）の図版
import math
from lib import Fig, place

def diamond(f, cx, cy, w, h, s, kind="wn"):
    f.poly([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)], kind, closed=True)
    f.text(cx, cy, s, size=13)

# ---- if 文の流れ図 ----
f = Fig("if-flow", 640, 260)
f.cbox(320, 25, 120, 30, "if", "pl", cls="m", rx=15)
f.arrow(320, 40, 320, 60)
diamond(f, 320, 95, 180, 70, "条件式")
f.parrow([(230, 95), (150, 95), (150, 135)], "真", lpt=(190, 84), lcls="g")
f.parrow([(410, 95), (490, 95), (490, 135)], "偽", lpt=(450, 84), lcls="r")
f.box(90, 135, 120, 40, "処理1", "ac")
f.box(430, 135, 120, 40, "処理2", "bx")
f.parrow([(150, 175), (150, 205), (320, 205), (320, 225)])
f.parrow([(490, 175), (490, 205), (320, 205)])
f.cbox(320, 240, 120, 30, "endif", "pl", cls="m", rx=15)
f.text(560, 40, "else がなければ\n偽のときは何もしない", "s")
f.save()
place("pseudo-branch", "if 文の形", "if-flow", "if 文の流れ：条件が真なら処理1、偽なら処理2")

# ---- while と do-while ----
f = Fig("loop-flow", 640, 300)
for ox, title, pre in ((0, "while（前判定）", True), (330, "do-while（後判定）", False)):
    cx = ox + 140
    f.text(cx, 18, title, "b", size=14)
    if pre:
        diamond(f, cx, 80, 150, 60, "条件式")
        f.arrow(cx, 35, cx, 50)
        f.arrow(cx, 110, cx, 150, "真", loff=(14, 0), lcls="g")
        f.box(cx - 60, 150, 120, 40, "処理", "ac")
        f.parrow([(cx - 60, 170), (cx - 105, 170), (cx - 105, 60), (cx - 4, 60)][:3] + [(cx - 75, 60)], cls="")
        f.parrow([(cx + 75, 80), (cx + 120, 80), (cx + 120, 250)], "偽", lpt=(cx + 100, 68), lcls="r")
        f.text(cx, 230, "最初に偽なら\n1回も実行しない", "s")
    else:
        f.arrow(cx, 35, cx, 60)
        f.box(cx - 60, 60, 120, 40, "処理", "ac")
        f.arrow(cx, 100, cx, 140)
        diamond(f, cx, 170, 150, 60, "条件式")
        f.parrow([(cx - 75, 170), (cx - 110, 170), (cx - 110, 50), (cx, 50)], "真", lpt=(cx - 122, 110), lcls="g")
        f.arrow(cx, 200, cx, 255, "偽", loff=(14, 0), lcls="r")
        f.text(cx + 120, 240, "必ず1回は\n実行する", "s")
f.save()
place("pseudo-loop", "3つの繰返し", "loop-flow", "前判定（while）と後判定（do-while）")

# ---- 二分探索 ----
f = Fig("binsearch-steps", 640, 270)
data = ["2", "5", "8", "12", "16", "23", "38"]
f.text(20, 20, "data（昇順）から 23 を探す", "b", anchor="start", size=13)
steps = [(1, 7, 4, "12 ＜ 23 → low ← 5"), (5, 7, 6, "23 ＝ 23 → 見つかった")]
for r, (lo, hi, mid, msg) in enumerate(steps):
    y = 60 + r * 110
    kinds = {}
    for i in range(7):
        if not (lo <= i + 1 <= hi):
            kinds[i] = "bx"
    kinds[mid - 1] = "ac" if r == 1 else "wn"
    f.cells(90, y, data, cw=48, ch=36, kinds=kinds, idx=1)
    f.text(80, y + 18, f"{r + 1}回目", "s", anchor="end")
    for v, name in ((lo, "low"), (hi, "high"), (mid, "mid")):
        x = 90 + (v - 1) * 48 + 24
        dy = 54 if name != "mid" else 70
        f.text(x + (-10 if name == "low" and v == mid else 0), y + dy, name, "m s" if name != "mid" else "m g")
    f.text(445, y + 18, msg, "s" if r == 0 else "g", anchor="start", size=12)
f.text(320, 258, "灰色はもう探さなくてよい範囲。1回ごとに範囲が半分になる", "s")
f.save()
place("binary-search", "二分探索のしくみ", "binsearch-steps", "二分探索で 23 を探す")

# ---- バブルソート 1周目 ----
f = Fig("bubble-pass", 640, 250)
rows = [(["4", "2", "9", "5"], 0, True), (["2", "4", "9", "5"], 1, False), (["2", "4", "9", "5"], 2, True), (["2", "4", "5", "9"], None, None)]
for r, (vals, j, swap) in enumerate(rows):
    y = 20 + r * 56
    kinds = {}
    if j is not None:
        kinds = {j: "wn" if swap else "ac", j + 1: "wn" if swap else "ac"}
    else:
        kinds = {3: "ac"}
    f.cells(120, y, vals, cw=46, ch=36, kinds=kinds)
    if j is not None:
        f.text(330, y + 18, f"data[{j + 1}] と data[{j + 2}] を比べる → " + ("逆なので交換" if swap else "そのまま"), "s", anchor="start")
        f.arrow(212, y + 40, 212, y + 52)
    else:
        f.text(330, y + 18, "1周目が終わると、最大の 9 が右端に決まる", "g", anchor="start", size=12)
f.save()
place("bubble-sort", "バブルソートのしくみ", "bubble-pass", "バブルソートの1周目（{4, 2, 9, 5}）")

# ---- クイックソート ----
f = Fig("quick-partition", 640, 210)
f.cells(200, 20, ["5", "3", "8", "1", "7"], cw=48, ch=34, kinds={0: "wn"})
f.text(185, 37, "基準 5", "s", anchor="end")
f.cells(60, 100, ["3", "1"], cw=48, ch=34)
f.box(280, 100, 48, 34, "5", "wn", cls="m", rx=0)
f.cells(440, 100, ["8", "7"], cw=48, ch=34)
f.text(80, 88, "5 より小さい", "s").text(520, 88, "5 より大きい", "s")
f.arrow(260, 54, 120, 100).arrow(320, 54, 304, 100).arrow(380, 54, 480, 100)
f.cells(200, 170, ["1", "3", "5", "7", "8"], cw=48, ch=34, kinds={i: "ac" for i in range(5)})
f.parrow([(108, 134), (108, 187), (200, 187)], cls="d")
f.parrow([(488, 134), (488, 187), (440, 187)], cls="d")
f.text(320, 160, "それぞれをまた分ける", "s")
f.save()
place("quick-merge", "クイックソート", "quick-partition", "クイックソート：基準より小さいものと大きいものに分ける")

# ---- マージソート ----
f = Fig("merge-tree", 640, 260)
def row(y, groups, kind="pl"):
    for x, vals in groups:
        f.cells(x, y, vals, cw=36, ch=30, kinds={i: kind for i in range(len(vals))})
row(15, [(248, ["4", "1", "3", "2"])])
row(70, [(150, ["4", "1"]), (418, ["3", "2"])], "bx")
row(125, [(110, ["4"]), (200, ["1"]), (380, ["3"]), (470, ["2"])], "bx")
row(180, [(150, ["1", "4"]), (418, ["2", "3"])], "ac")
row(225, [(248, ["1", "2", "3", "4"])], "ac")
for a, b in (((290, 45), (186, 70)), ((350, 45), (454, 70)), ((168, 100), (128, 125)), ((204, 100), (218, 125)), ((436, 100), (398, 125)), ((472, 100), (488, 125))):
    f.arrow(*a, *b, cls="d")
for a, b in (((128, 155), (168, 180)), ((218, 155), (204, 180)), ((398, 155), (436, 180)), ((488, 155), (472, 180)), ((186, 210), (270, 225)), ((454, 210), (370, 225))):
    f.arrow(*a, *b, cls="gr")
f.text(40, 100, "分ける", "s").text(40, 200, "まとめる\n（マージ）", "g", size=12)
f.save()
place("quick-merge", "マージソート", "merge-tree", "マージソート：1個ずつになるまで分けて、整列しながらまとめる")

# ---- 再帰の呼び出しと戻り ----
f = Fig("recursion-stack", 640, 260)
calls = ["fact(4)", "fact(3)", "fact(2)", "fact(1)"]
rets = ["4 × 6 ＝ 24", "3 × 2 ＝ 6", "2 × 1 ＝ 2", "1（終了条件）"]
for i, (c, r) in enumerate(zip(calls, rets)):
    x, y = 30 + i * 70, 20 + i * 55
    f.box(x, y, 110, 40, c, "wn" if i == 3 else "pl", cls="m b")
    f.text(380, y + 20, f"{r} を返す", "g" if i == 0 else "s", anchor="start", size=13)
    if i < 3:
        f.arrow(x + 55, y + 40, x + 90, y + 55, "呼ぶ", loff=(-20, 0))
        lx, ly = x + 70 + 110, y + 55 + 20
        f.curve(lx, ly, lx + 30, y + 20, x + 112, y + 20, cls="gr")
f.text(320, 245, "深く潜っていき、終了条件で止まったら、戻りながら計算する", "s")
f.save()
place("recursion", "呼び出しを追う", "recursion-stack", "fact(4) の呼び出しと戻り")

# ---- 配列のスタック ----
f = Fig("stack-array", 640, 240)
for c, (title, vals, top) in enumerate((("push(1) → push(2)", ["1", "2", "", ""], 2), ("pop() で 2 を取り出す", ["1", "", "", ""], 1), ("push(3)", ["1", "3", "", ""], 2))):
    ox = 20 + c * 195
    f.text(ox + 70, 18, title, "b", size=12)
    for i, v in enumerate(vals):
        y = 190 - i * 38
        f.box(ox + 40, y, 70, 36, v, "ac" if v else "pl", cls="m", rx=0)
        f.text(ox + 30, y + 18, str(i + 1), "s m", anchor="end")
    yt = 190 - (top - 1) * 38 + 18
    f.arrow(ox + 160, yt, ox + 114, yt)
    f.text(ox + 165, yt, f"top＝{top}", "m g", anchor="start", size=12)
f.save()
place("stack-impl", "配列でスタックを作る", "stack-array", "配列と top でスタックを作る")

# ---- リングバッファ ----
f = Fig("ring-buffer", 640, 260)
cx, cy, R = 170, 130, 80
for i in range(5):
    a = math.radians(-90 + i * 72)
    x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    f.box(x - 26, y - 20, 52, 40, ["A", "B", "C", "", ""][i], "ac" if i < 3 else "pl", cls="m", rx=4)
    f.text(cx + (R + 42) * math.cos(a), cy + (R + 42) * math.sin(a), str(i + 1), "s m")
for i in range(5):
    a1, a2 = math.radians(-90 + i * 72 + 22), math.radians(-90 + (i + 1) * 72 - 22)
    f.curve(cx + R * math.cos(a1), cy + R * math.sin(a1), cx + (R + 18) * math.cos((a1 + a2) / 2), cy + (R + 18) * math.sin((a1 + a2) / 2), cx + R * math.cos(a2), cy + R * math.sin(a2), cls="gr")
f.text(cx, cy, "5 の次は\n1 に戻る", "s")
f.text(330, 60, "配列の最後と先頭をつないで、輪のように使う", "b", anchor="start", size=13)
f.text(330, 100, "tail ← (tail mod n) ＋ 1", "m", anchor="start")
f.text(330, 130, "tail ＝ 5 → (5 mod 5) ＋ 1 ＝ 1", "s m", anchor="start")
f.text(330, 170, "取り出して空いた前の場所を\nむだなく使い回せる", "s", anchor="start")
f.save()
place("stack-impl", "リングバッファ", "ring-buffer", "リングバッファ（要素数 5）")

# ---- 連結リストの挿入 ----
f = Fig("list-insert", 640, 260)
def node(x, y, v, k="pl"):
    f.box(x, y, 50, 36, v, k, cls="m b", rx=0).box(x + 50, y, 34, 36, "", "bx", rx=0)
    f.text(x + 67, y + 50, "next", "s m", size=10)
for r, title in enumerate(("① q.next ← p.next", "② p.next ← q")):
    y = 30 + r * 115
    f.text(20, y - 12, title, "b m", anchor="start", size=13)
    node(40, y + 10, "p")
    node(420, y + 10, "r")
    node(230, y + 55, "q", "ac")
    if r == 0:
        f.arrow(108, y + 28, 420, y + 28)
    else:
        f.arrow(108, y + 28, 420, y + 28, cls="d")
        f.text(265, y + 18, "×", "r")
        f.parrow([(108, y + 34), (160, y + 73), (230, y + 73)], cls="gr")
    f.parrow([(298, y + 73), (360, y + 73), (420, y + 34)], cls="gr" if r == 0 else "")
f.text(560, 120, "先に新しい q を\nつないでから\np をつなぎ替える", "s")
f.save()
place("linked-list", "挿入", "list-insert", "p のうしろに q を挿入する順番")

# ---- ハッシュ表と衝突 ----
f = Fig("hash-collision", 640, 250)
f.text(20, 20, "ハッシュ関数：値 mod 7 ＋ 1", "b", anchor="start", size=13)
vals = ["", "15", "23", "", "", "", ""]
f.cells(150, 60, vals, cw=50, ch=36, kinds={1: "ac", 2: "ac"}, idx=1)
f.box(20, 60, 60, 36, "15", "pl", cls="m")
f.box(20, 110, 60, 36, "23", "pl", cls="m")
f.box(20, 170, 60, 36, "8", "wn", cls="m")
f.curve(80, 80, 160, 135, 222, 98, cls="")
f.curve(80, 128, 240, 150, 272, 98, cls="")
f.parrow([(80, 188), (225, 188), (225, 98)], cls="rd")
f.text(235, 150, "8 mod 7 ＋ 1 ＝ 2 → 衝突！", "r", anchor="start", size=12)
f.text(320, 210, "オープンアドレス法：空いている次の位置（4）に入れる", "s", anchor="start", size=12)
f.text(320, 232, "チェイン法：2番目から連結リストでつなぐ", "s", anchor="start", size=12)
f.save()
place("hash-table", "ハッシュ表", "hash-collision", "ハッシュ表と衝突（シノニム）")
