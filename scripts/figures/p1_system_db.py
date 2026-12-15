# システム構成要素・ソフトウェア・ハードウェア・マルチメディア・データベースの図版
import math
from lib import Fig, place

# ---- デュアルとデュプレックス ----
f = Fig("dual-duplex", 640, 230)
f.text(160, 20, "デュアルシステム", "b")
f.box(30, 50, 110, 50, "システム1", "ac", sub="処理中")
f.box(180, 50, 110, 50, "システム2", "ac", sub="同じ処理中")
f.arrow(140, 75, 180, 75, both=True)
f.box(85, 140, 150, 44, "結果を照合", "pl")
f.arrow(85, 100, 130, 140)
f.arrow(235, 100, 190, 140)
f.text(160, 210, "2組とも働き、結果を比べる", "s")
f.line(320, 15, 320, 215, "ln mu")
f.text(480, 20, "デュプレックスシステム", "b")
f.box(350, 50, 110, 50, "主系", "ac", sub="本番の処理")
f.box(500, 50, 110, 50, "待機系", "bx", sub="控えている")
f.box(350, 140, 110, 44, "故障！", "ng", cls="r")
f.arrow(405, 100, 405, 140, cls="rd")
f.parrow([(460, 162), (555, 162), (555, 100)], cls="gr", label="切り替えて引き継ぐ", lpt=(555, 182), lcls="g")
f.text(480, 210, "ホットスタンバイ（速い）／コールドスタンバイ（遅い）", "s", size=11)
f.save()
place("system-config", "デュアルシステムとデュプレックスシステム", "dual-duplex", "デュアルシステムとデュプレックスシステム")

# ---- 3層クライアントサーバ ----
f = Fig("three-tier", 640, 190)
cols = [("プレゼンテーション層", "画面の表示・入力", "ブラウザ"), ("ファンクション層", "業務の処理", "アプリケーションサーバ"), ("データベースアクセス層", "データの保存・取出し", "データベースサーバ")]
for i, (a, b, c) in enumerate(cols):
    x = 15 + i * 215
    f.box(x, 30, 185, 70, a, "ac" if i == 1 else "bx", cls="b", size=13, sub=b)
    f.box(x + 22, 125, 140, 40, c, "pl", size=12)
    f.line(x + 92, 100, x + 92, 125, "ln mu")
for i in range(2):
    x = 200 + i * 215
    f.arrow(x, 55, x + 30, 55)
    f.arrow(x + 30, 75, x, 75)
f.save()
place("client-server", "3層クライアントサーバ", "three-tier", "3層クライアントサーバ：画面・処理・データを分ける")

# ---- 直列と並列 ----
f = Fig("avail-series-parallel", 640, 220)
f.text(150, 20, "直列：全部が動いて初めて動く", "b", size=13)
f.line(20, 80, 60, 80)
f.box(60, 55, 70, 50, "A", "ac", cls="b")
f.line(130, 80, 170, 80)
f.box(170, 55, 70, 50, "B", "ac", cls="b")
f.line(240, 80, 280, 80)
f.text(150, 140, "稼働率 ＝ A × B", "m")
f.text(150, 165, "0.9 × 0.9 ＝ 0.81", "s m")
f.text(480, 20, "並列：どれか1つ動けば動く", "b", size=13)
f.poly([(340, 100), (380, 100), (380, 60), (420, 60)])
f.poly([(380, 100), (380, 140), (420, 140)])
f.box(420, 37, 70, 46, "A", "ac", cls="b")
f.box(420, 117, 70, 46, "B", "ac", cls="b")
f.poly([(490, 60), (530, 60), (530, 140), (490, 140)])
f.line(530, 100, 570, 100)
f.text(480, 185, "稼働率 ＝ 1 －（1 － A）（1 － B）", "m")
f.text(480, 208, "1 － 0.1 × 0.1 ＝ 0.99", "s m")
f.save()
place("availability", "直列と並列", "avail-series-parallel", "直列と並列のつなぎ方（稼働率 0.9 の装置2台）")

# ---- RAID ----
f = Fig("raid-stripes", 640, 250)
def disk(x, y, items, kinds, label):
    f.box(x, y, 56, 130, "", "nf", rx=8)
    for i, (t, k) in enumerate(zip(items, kinds)):
        f.box(x + 6, y + 8 + i * 30, 44, 26, t, k, cls="m", size=12, rx=3)
    f.text(x + 28, y + 145, label, "s")
f.text(80, 20, "RAID0：分けて書く", "b", size=13)
disk(20, 40, ["A1", "A3", "A5", "A7"], ["pl"] * 4, "ディスク1")
disk(85, 40, ["A2", "A4", "A6", "A8"], ["pl"] * 4, "ディスク2")
f.text(80, 215, "速いが、1台壊れると読めない", "s", size=11)
f.text(275, 20, "RAID1：同じものを2台に", "b", size=13)
disk(215, 40, ["A", "B", "C", "D"], ["pl"] * 4, "ディスク1")
disk(280, 40, ["A", "B", "C", "D"], ["ac"] * 4, "ディスク2")
f.text(275, 215, "1台壊れても大丈夫。容量は半分", "s", size=11)
f.text(510, 20, "RAID5：パリティも分散", "b", size=13)
P = "wn"
disk(415, 40, ["A1", "B1", "C1", "Pd"], ["pl", "pl", "pl", P], "1")
disk(480, 40, ["A2", "B2", "Pc", "D1"], ["pl", "pl", P, "pl"], "2")
disk(545, 40, ["A3", "Pb", "C2", "D2"], ["pl", P, "pl", "pl"], "3")
f.text(510, 215, "P＝パリティ。1台壊れても復元できる", "s", size=11)
f.text(510, 238, "使える容量は n－1 台ぶん", "s", size=11)
f.save()
place("raid", "RAID の種類", "raid-stripes", "RAID0・RAID1・RAID5 のデータの置き方")

# ---- 待ち行列 ----
f = Fig("queue-curve", 640, 285)
f.text(150, 20, "窓口に並ぶ（M/M/1）", "b", size=13)
for i in range(4):
    f.circle(40 + i * 34, 80, 13, "", "bx")
f.arrow(170, 80, 200, 80)
f.box(200, 55, 90, 50, "窓口", "ac", sub="サービス")
f.text(85, 115, "待ち行列", "s")
f.text(150, 150, "利用率 ρ ＝ サービス時間 ÷ 到着間隔", "s")
f.text(150, 175, "待ち時間 ＝ ρ ÷（1 － ρ）× サービス時間", "s")
x0, y0, W, H = 360, 240, 260, 200
f.axes(x0, y0, W, H, "", "待ち時間（サービス時間の何倍）")
f.text(x0 + W, y0 + 34, "利用率 ρ", "s", anchor="end")
pts = []
for i in range(0, 93):
    r = i / 100
    v = r / (1 - r)
    if v > 11.5:
        break
    pts.append((x0 + r * 250, y0 - v * 15))
f.poly(pts, "ln gr")
for r in (0.5, 0.75, 0.9):
    v = r / (1 - r)
    x, y = x0 + r * 250, y0 - v * 15
    f.circle(x, y, 4, "", "ac")
    f.line(x, y, x, y0, "ln mu d")
    f.text(x, y0 + 14, str(r), "s m")
    f.text(x - 8, y, f"{v:g}倍", "s", anchor="end")
f.save()
place("performance", "待ち行列の考え方", "queue-curve", "利用率が1に近づくと、待ち時間は急に長くなる")

# ---- ソフトウェアの階層 ----
f = Fig("software-layers", 640, 230)
layers = [("利用者", "pl", ""), ("応用ソフトウェア（アプリ）", "ac", "表計算・ブラウザ・ゲーム"), ("ミドルウェア", "bx", "DBMS・Webサーバ"), ("OS（基本ソフトウェア）", "wn", "Windows・Linux・Android"), ("ハードウェア", "bx", "CPU・メモリ・ディスク")]
for i, (t, k, sub) in enumerate(layers):
    y = 15 + i * 42
    f.box(120, y, 300, 36, t, k, cls="b" if i in (1, 3) else "", size=13)
    if sub:
        f.text(435, y + 18, sub, "s", anchor="start")
f.text(100, 120, "上の層は\n下の層の\n機能を使う", "s", anchor="end")
f.arrow(105, 165, 105, 85)
f.save()
place("os", "ソフトウェアの分類", "software-layers", "ソフトウェアの階層")

# ---- タスクの状態 ----
f = Fig("task-state", 640, 230)
f.circle(130, 120, 52, "実行可能", "bx", cls="b")
f.circle(330, 50, 45, "実行", "ac", cls="b")
f.circle(330, 190, 40, "待ち", "wn", cls="b")
f.arrow(30, 120, 78, 120, "生成", loff=(0, -12))
f.curve(170, 85, 220, 40, 285, 45, "ディスパッチ", lpt=(205, 42))
f.curve(290, 70, 225, 110, 182, 115, "時間切れ", lpt=(250, 125))
f.arrow(330, 95, 330, 150, "入出力の開始", loff=(10, 0), lcls="s")
f.curve(292, 200, 200, 200, 165, 162, "入出力の完了", lpt=(220, 215))
f.arrow(375, 50, 440, 50, "終了", loff=(0, -12))
f.text(470, 115, "CPUを使えるのは\n「実行」の1つだけ", "s", anchor="start")
f.text(470, 175, "待ちから直接\n実行には移らない", "s", anchor="start")
f.save()
place("task", "タスクの3つの状態", "task-state", "タスクの状態遷移")

# ---- ページング ----
f = Fig("paging", 640, 250)
f.text(80, 18, "プログラム（仮想記憶）", "b", size=13)
for i in range(5):
    f.box(30, 35 + i * 38, 100, 32, f"ページ{i}", "ac" if i in (0, 2) else "pl", size=12, rx=0)
f.text(320, 18, "主記憶", "b", size=13)
mem = [("ページ2", "ac"), ("別のプログラム", "bx"), ("ページ0", "ac"), ("空き", "pl")]
for i, (t, k) in enumerate(mem):
    f.box(260, 35 + i * 38, 120, 32, t, k, size=12, rx=0)
f.text(550, 18, "補助記憶", "b", size=13)
f.box(490, 35, 120, 180, "", "bx", rx=10)
for i, t in enumerate(["ページ1", "ページ3", "ページ4"]):
    f.box(505, 55 + i * 45, 90, 32, t, "pl", size=12, rx=0)
f.arrow(130, 51, 260, 127)
f.arrow(130, 127, 260, 51)
f.arrow(490, 160, 380, 150, "ページイン", loff=(0, 14))
f.arrow(380, 110, 490, 100, "ページアウト", loff=(0, -12))
f.text(320, 225, "主記憶にないページを使う → ページフォールト → ページイン", "s")
f.save()
place("virtual-memory", "ページング", "paging", "ページング：必要なページだけを主記憶に置く")

# ---- ディレクトリとパス ----
f = Fig("dir-tree", 640, 270)
nodes = {"/": (60, 30), "home": (60, 85), "tsukino": (60, 140), "docs": (40, 195), "music": (200, 195), "report.txt": (40, 245)}
f.box(20, 15, 80, 30, "/（ルート）", "bx", size=12)
f.box(20, 70, 80, 30, "home", "pl", cls="m")
f.box(20, 125, 80, 30, "tsukino", "pl", cls="m")
f.box(20, 180, 80, 30, "docs", "pl", cls="m")
f.box(160, 180, 80, 30, "music", "ac", cls="m")
f.box(10, 230, 110, 30, "report.txt", "wn", cls="m")
f.line(60, 45, 60, 70).line(60, 100, 60, 125).line(60, 155, 60, 180).line(60, 210, 60, 230)
f.poly([(60, 167), (200, 167), (200, 180)])
f.text(250, 195, "← カレントディレクトリ", "s", anchor="start")
f.curve(185, 180, 175, 135, 102, 137, cls="gr")
f.text(170, 128, "..（親へ）", "g", anchor="start", size=12)
f.curve(102, 148, 140, 175, 102, 192, cls="gr")
f.text(132, 210, "docs へ", "g", anchor="start", size=12)
f.box(330, 20, 290, 64, "", "pl")
f.text(475, 40, "絶対パス（ルートから）", "b", size=13)
f.text(475, 66, "/home/tsukino/docs/report.txt", "m", size=13)
f.box(330, 100, 290, 64, "", "ac")
f.text(475, 120, "相対パス（music から）", "b", size=13)
f.text(475, 146, "../docs/report.txt", "m", size=13)
f.save()
place("file-system", "ディレクトリとパス", "dir-tree", "絶対パスと相対パス")

# ---- 論理ゲート ----
f = Fig("logic-gates", 640, 170)
def gate(x, y, kind):
    if kind == "AND":
        f.path(f"M{x},{y-22} L{x+28},{y-22} A22,22 0 0 1 {x+28},{y+22} L{x},{y+22} Z", "pl")
        out = x + 50
    elif kind in ("OR", "XOR"):
        f.path(f"M{x},{y-22} Q{x+40},{y-22} {x+56},{y} Q{x+40},{y+22} {x},{y+22} Q{x+12},{y} {x},{y-22} Z", "pl")
        if kind == "XOR":
            f.path(f"M{x-8},{y-22} Q{x+4},{y} {x-8},{y+22}", "ln")
        out = x + 56
    else:
        f.path(f"M{x},{y-20} L{x+40},{y} L{x},{y+20} Z", "pl")
        f.circle(x + 45, y, 5, "", "pl")
        out = x + 50
    return out
for i, (k, expr, tt) in enumerate([("AND", "両方1で1", "0 0 0 1"), ("OR", "どちらか1で1", "0 1 1 1"), ("XOR", "異なると1", "0 1 1 0"), ("NOT", "反対にする", "1 0")]):
    cx = 30 + i * 155
    y = 70
    if k == "NOT":
        f.line(cx - 10, y, cx + 15, y)
        out = gate(cx + 15, y, k)
    else:
        f.line(cx - 10, y - 11, cx + 12, y - 11).line(cx - 10, y + 11, cx + 12, y + 11)
        out = gate(cx + 10, y, k)
    f.line(out, y, out + 25, y)
    f.text(cx + 45, 18, k, "b m")
    f.text(cx + 45, 120, expr, "s")
    f.text(cx + 45, 145, "出力 " + tt, "s m")
f.save()
place("logic-circuit", "基本のゲート", "logic-gates", "基本の論理ゲートの記号", note="出力は、入力が 00・01・10・11（NOT は 0・1）のときの値")

# ---- 標本化と量子化 ----
f = Fig("sampling", 640, 250)
x0, y0, W, H = 50, 210, 560, 180
f.axes(x0, y0, W + 20, H + 10, "時間", "音の大きさ")
for q in range(1, 8):
    y = y0 - q * 22
    f.line(x0, y, x0 + W, y, "ln mu d")
    f.text(x0 - 8, y, str(q), "s m", anchor="end")
wave = [(x0 + t * 2, y0 - 88 - 70 * math.sin(t / 280 * 2 * math.pi * 1.6) * (0.75 + 0.25 * math.cos(t / 40))) for t in range(0, 281)]
f.poly(wave, "ln mu")
for i in range(0, 15):
    t = i * 20
    if t > 280:
        break
    x = x0 + t * 2
    yv = y0 - 88 - 70 * math.sin(t / 280 * 2 * math.pi * 1.6) * (0.75 + 0.25 * math.cos(t / 40))
    q = round((y0 - yv) / 22)
    yq = y0 - q * 22
    f.line(x, y0, x, yq, "ln gr")
    f.circle(x, yq, 4, "", "ac")
f.text(x0 + W - 6, 22, "縦線の間隔＝標本化（サンプリング周波数）", "s", anchor="end")
f.text(x0 + W - 6, 40, "横線の段＝量子化（量子化ビット数）", "s", anchor="end")
f.save()
place("media-size", "音声のデータ量", "sampling", "標本化（一定の間隔で測る）と量子化（段階の値に丸める）", at="start")

# ---- 関係データベースの用語 ----
f = Fig("db-table", 640, 230)
rows = [["社員番号", "氏名", "部署コード"], ["1001", "月野 ゆい", "D01"], ["1002", "星川 りく", "D02"], ["1003", "空野 はる", "D01"]]
f.table(70, 40, rows, [110, 130, 110], rh=34, kinds={(2, 0): "wn", (2, 1): "wn", (2, 2): "wn"})
f.text(125, 20, "主キー", "g")
f.rect(70, 40, 110, 136, "nf", 0)
f.arrow(445, 125, 425, 125)
f.text(450, 125, "行（タプル・レコード）", "s", anchor="start")
f.parrow([(245, 190), (245, 178)])
f.text(245, 205, "列（属性・フィールド）", "s")
f.text(370, 20, "表＝関係（リレーション）", "s")
f.arrow(445, 57, 425, 57)
f.text(450, 57, "外部キー", "s", anchor="start")
f.text(450, 75, "部署の表の主キーを参照", "s", anchor="start", size=11)
f.save()
place("db-basics", "関係データベースの用語", "db-table", "表の各部分の呼び方")

# ---- E-R図（多重度） ----
f = Fig("er-many", 640, 220)
def ent(x, y, t, k="pl"):
    f.box(x, y, 110, 46, t, k, cls="b")
f.text(20, 20, "1対多：部署と社員", "b", anchor="start", size=13)
ent(30, 35, "部署")
ent(300, 35, "社員")
f.arrow(140, 58, 300, 58)
f.text(155, 45, "1", "s m").text(285, 45, "多", "s")
f.text(470, 58, "矢印の先が「多」の側", "s", anchor="start")
f.text(20, 120, "多対多は、間に連関エンティティを入れて分ける", "b", anchor="start", size=13)
ent(30, 140, "学生")
ent(265, 140, "履修", "ac")
ent(500, 140, "科目")
f.arrow(140, 163, 265, 163)
f.arrow(500, 163, 375, 163)
f.text(320, 205, "履修（学籍番号, 科目番号）", "s m")
f.save()
place("er", "多重度（カーディナリティ）", "er-many", "E-R図の多重度")

# ---- 正規化で表を分ける ----
f = Fig("normalize-split", 640, 280)
f.text(20, 18, "正規化する前（1つの表）", "b", anchor="start", size=13)
f.table(20, 30, [["注文番号", "顧客名", "顧客住所", "商品名", "単価", "数量"], ["1", "月野", "東京", "ペン", "100", "3"], ["2", "月野", "東京", "ノート", "200", "1"]],
        [70, 60, 75, 70, 50, 45], rh=26, kinds={(1, 1): "wn", (1, 2): "wn", (2, 1): "wn", (2, 2): "wn"})
f.text(400, 82, "← 顧客の住所がくり返し入る", "s", anchor="start")
f.arrow(200, 115, 200, 145, "分ける", loff=(30, 0))
f.text(20, 160, "正規化したあと", "b", anchor="start", size=13)
f.table(20, 172, [["注文番号", "顧客番号", "商品番号", "数量"], ["1", "C1", "P1", "3"], ["2", "C1", "P2", "1"]], [70, 70, 70, 45], rh=26)
f.table(300, 172, [["顧客番号", "顧客名", "住所"], ["C1", "月野", "東京"]], [70, 55, 55], rh=26)
f.table(500, 172, [["商品番号", "商品名", "単価"], ["P1", "ペン", "100"], ["P2", "ノート", "200"]], [55, 50, 35], rh=26)
f.text(150, 265, "注文", "s").text(390, 240, "顧客", "s").text(570, 265, "商品", "s")
f.save()
place("normalization", "第1〜第3正規形", "normalize-split", "注文表を正規化して、顧客と商品を別の表に分ける")

# ---- 内部結合と外部結合 ----
f = Fig("sql-join", 640, 270)
f.text(20, 15, "社員", "b", anchor="start", size=13)
f.table(20, 25, [["氏名", "部署コード"], ["月野", "D01"], ["星川", "D02"], ["空野", "D09"]], [70, 80], rh=26, kinds={(3, 0): "wn", (3, 1): "wn"})
f.text(210, 15, "部署", "b", anchor="start", size=13)
f.table(210, 25, [["部署コード", "部署名"], ["D01", "総務"], ["D02", "開発"]], [80, 60], rh=26)
f.text(20, 145, "空野の D09 は部署の表にない", "s", anchor="start")
f.text(390, 15, "INNER JOIN（内部結合）", "b", anchor="start", size=13)
f.table(390, 25, [["氏名", "部署名"], ["月野", "総務"], ["星川", "開発"]], [80, 80], rh=26)
f.text(390, 135, "LEFT OUTER JOIN（左外部結合）", "b", anchor="start", size=13)
f.table(390, 145, [["氏名", "部署名"], ["月野", "総務"], ["星川", "開発"], ["空野", "NULL"]], [80, 80], rh=26, kinds={(3, 0): "wn", (3, 1): "wn"})
f.text(390, 260, "左の表の行は、相手がなくても残る", "s", anchor="start")
f.arrow(360, 80, 385, 80)
f.arrow(360, 190, 385, 190)
f.save()
place("sql-join", "結合", "sql-join", "内部結合と左外部結合のちがい")

# ---- デッドロック ----
f = Fig("deadlock", 640, 220)
f.box(40, 80, 140, 60, "トランザクション1", "bx", cls="b", size=13)
f.box(460, 80, 140, 60, "トランザクション2", "bx", cls="b", size=13)
f.box(270, 20, 100, 44, "データA", "ac", cls="b")
f.box(270, 156, 100, 44, "データB", "ac", cls="b")
f.arrow(270, 42, 160, 80, "ロック中", lcls="g", cls="gr", loff=(-10, -10))
f.arrow(370, 178, 480, 140, "ロック中", lcls="g", cls="gr", loff=(10, 12))
f.arrow(160, 140, 270, 178, "Bを待つ", cls="rd d", loff=(-12, 10))
f.arrow(480, 80, 370, 42, "Aを待つ", cls="rd d", loff=(12, -10))
f.text(320, 110, "お互いに待ち合って\nどちらも進めない", "r")
f.save()
place("transaction", "デッドロック", "deadlock", "デッドロック：相手のロックの解除を待ち合う")

# ---- チェックポイントと障害回復 ----
f = Fig("recovery-timeline", 640, 250)
cp, fail = 250, 470
f.line(cp, 30, cp, 205, "ln am")
f.text(cp, 20, "チェックポイント", "s")
f.line(fail, 30, fail, 205, "ln rd")
f.text(fail, 20, "障害発生", "r")
rows = [("T1", 60, 190, True, "何もしない", ""), ("T2", 170, 380, True, "ロールフォワード", "gr"), ("T3", 320, None, False, "ロールバック", "am")]
for i, (t, s, e, com, act, c) in enumerate(rows):
    y = 65 + i * 50
    f.text(30, y, t, "b m")
    end = e if e else fail
    f.line(s, y, end, y, "ln " + (c or "mu"))
    f.circle(s, y, 4, "", "pl")
    if com:
        f.box(e - 2, y - 9, 18, 18, "", "ac", rx=2)
        f.text(e + 7, y - 20, "コミット", "s", size=10)
    else:
        f.text(fail - 8, y - 14, "未コミット", "s", size=10, anchor="end")
    f.text(490, y, act, "g" if c == "gr" else ("b" if c == "am" else "s"), anchor="start", size=12)
f.arrow(40, 225, 600, 225)
f.text(600, 240, "時間", "s", anchor="end")
f.save()
place("recovery", "システム障害からの回復", "recovery-timeline", "システム障害の回復：トランザクションごとの扱い")
