# ネットワーク・セキュリティ・開発技術の図版
import math
from lib import Fig, place

def pc(f, x, y, t="PC", k="pl"):
    f.box(x, y, 56, 34, t, k, size=12)

# ---- LAN と WAN ----
f = Fig("lan-wan", 640, 210)
for ox, name in ((20, "東京本社の LAN"), (420, "大阪支店の LAN")):
    f.box(ox, 30, 200, 160, "", "nf", rx=12)
    f.text(ox + 100, 48, name, "b", size=13)
    f.box(ox + 70, 70, 60, 30, "スイッチ", "bx", size=11)
    for i in range(3):
        pc(f, ox + 8 + i * 64, 140)
        f.line(ox + 100, 100, ox + 36 + i * 64, 140, "ln mu")
f.box(270, 70, 100, 40, "WAN", "ac", cls="b", sub="")
f.arrow(220, 85, 270, 85, both=True)
f.arrow(370, 85, 420, 85, both=True)
f.text(320, 130, "通信事業者の回線で\n離れた拠点をつなぐ", "s")
f.save()
place("network-basics", "LAN と WAN", "lan-wan", "LAN（建物の中）と WAN（拠点の間）")

# ---- OSI と中継機器 ----
f = Fig("osi-devices", 640, 330)
layers = ["アプリケーション層", "プレゼンテーション層", "セッション層", "トランスポート層", "ネットワーク層", "データリンク層", "物理層"]
for i, t in enumerate(layers):
    n = 7 - i
    y = 15 + i * 42
    k = "ac" if n == 3 else ("wn" if n == 2 else ("bx" if n == 1 else "pl"))
    f.box(60, y, 200, 36, t, k, size=13)
    f.text(45, y + 18, f"第{n}層", "s", anchor="end")
dev = [(1, "リピータ", "電気信号を増幅する"), (2, "スイッチングハブ・ブリッジ", "MACアドレスで転送先を選ぶ"), (3, "ルータ", "IPアドレスで経路を選ぶ"), (5, "ゲートウェイ", "プロトコルのちがいを変換する")]
for n, name, sub in dev:
    y = 15 + (7 - n) * 42 + 18
    if n == 5:
        f.line(270, 15 + 2, 270, 15 + 4 * 42 - 8, "ln am")
        y = 15 + 1.5 * 42 + 18
    f.arrow(345, y, 268 if n != 5 else 276, y)
    f.text(355, y - 9, name, "b", anchor="start", size=13)
    f.text(355, y + 10, sub, "s", anchor="start")
f.save()
place("osi", "層ごとの中継機器", "osi-devices", "OSI基本参照モデルの7層と、層ごとの中継機器")

# ---- カプセル化 ----
f = Fig("encapsulation", 640, 230)
rows = [("アプリケーション", [], "データ"), ("トランスポート", ["TCP"], "セグメント"), ("ネットワーク", ["IP", "TCP"], "パケット"), ("データリンク", ["イーサ", "IP", "TCP"], "フレーム")]
for i, (lay, hs, unit) in enumerate(rows):
    y = 20 + i * 50
    f.text(20, y + 17, lay, "s", anchor="start")
    x = 360 - len(hs) * 56
    for j, h in enumerate(hs):
        f.box(x + j * 56, y, 56, 34, h, "wn" if j == 0 else "bx", size=12, rx=0)
    f.box(360, y, 140, 34, "データ", "ac", rx=0)
    if i == 3:
        f.box(500, y, 40, 34, "FCS", "bx", size=11, rx=0)
    f.text(560, y + 17, unit, "s", anchor="start")
f.arrow(140, 30, 140, 190, "送るとき\nヘッダを付ける", loff=(-12, 0), lcls="s")
f.text(320, 222, "受け取る側は、下の層から順にヘッダを外していく", "s")
f.save()
place("osi", "カプセル化", "encapsulation", "カプセル化：層を下るたびにヘッダが付く")

# ---- TCP/IP の4階層 ----
f = Fig("tcpip-layers", 640, 230)
osi = ["7 アプリケーション", "6 プレゼンテーション", "5 セッション", "4 トランスポート", "3 ネットワーク", "2 データリンク", "1 物理"]
for i, t in enumerate(osi):
    f.box(20, 15 + i * 29, 170, 27, t, "pl", size=12, rx=0)
f.text(105, 222, "OSI", "s")
tl = [("アプリケーション層", 0, 3, "HTTP・SMTP・POP3・DNS", "ac"), ("トランスポート層", 3, 1, "TCP・UDP", "bx"), ("インターネット層", 4, 1, "IP・ICMP", "wn"), ("ネットワークインタフェース層", 5, 2, "イーサネット・ARP", "bx")]
for t, start, n, proto, k in tl:
    y = 15 + start * 29
    f.box(220, y, 210, n * 29 - 2, t, k, size=13, rx=0)
    f.text(445, y + (n * 29 - 2) / 2, proto, "m", anchor="start", size=13)
f.text(325, 222, "TCP/IP", "s")
f.save()
place("tcpip", "TCP/IP の4階層", "tcpip-layers", "TCP/IP の4階層と OSI の対応")

# ---- ネットワーク部とホスト部 ----
f = Fig("ip-net-host", 640, 170)
octs = ["192", "168", "1", "10"]
for i, o in enumerate(octs):
    f.box(40 + i * 140, 40, 130, 40, o, "ac" if i < 3 else "wn", cls="m b", rx=0)
    f.text(105 + i * 140, 95, "8ビット", "s")
    if i < 3:
        f.text(175 + i * 140, 60, ".", "b")
f.line(40, 115, 450, 115, "ln gr")
f.line(40, 110, 40, 120, "ln gr").line(450, 110, 450, 120, "ln gr")
f.text(245, 132, "ネットワーク部（24ビット）：どのネットワークか", "g", size=13)
f.line(460, 115, 590, 115, "ln am")
f.text(525, 132, "ホスト部（8ビット）", "b", size=13)
f.text(525, 152, "どの機器か", "s")
f.text(320, 20, "192.168.1.10/24", "m b", size=16)
f.save()
place("ip-address", "ネットワーク部とホスト部", "ip-net-host", "/24 なら、先頭24ビットがネットワーク部")

# ---- NAT ----
f = Fig("nat", 640, 200)
f.box(20, 20, 260, 160, "", "nf", rx=12)
f.text(150, 38, "社内（プライベートアドレス）", "s")
pc(f, 40, 60, "PC1")
pc(f, 40, 120, "PC2")
f.text(110, 77, "192.168.1.11", "m", size=12, anchor="start")
f.text(110, 137, "192.168.1.12", "m", size=12, anchor="start")
f.box(310, 70, 110, 60, "ルータ", "ac", cls="b", sub="NAT・NAPT")
f.line(215, 77, 310, 95, "ln mu").line(215, 137, 310, 105, "ln mu")
f.text(365, 150, "グローバルアドレス", "s")
f.text(365, 168, "203.0.113.5", "m", size=12)
f.box(500, 70, 120, 60, "インターネット", "bx")
f.arrow(420, 100, 500, 100, both=True)
f.text(320, 195, "社内のアドレスを、インターネットで使うグローバルアドレスに変換する", "s")
f.save()
place("ip-address", "プライベートアドレスと NAT", "nat", "NAT：プライベートアドレスとグローバルアドレスの変換")

# ---- ルーティング ----
f = Fig("routing", 640, 240)
f.box(20, 90, 130, 50, "192.168.1.0/24", "pl", cls="m", size=12)
f.box(230, 90, 100, 50, "ルータA", "ac", cls="b")
f.box(430, 20, 100, 44, "ルータB", "bx")
f.box(430, 170, 100, 44, "ルータC", "bx")
f.box(560, 20, 70, 44, "10.0.0.0/8", "pl", cls="m", size=10)
f.box(560, 170, 70, 44, "外部", "pl", size=12)
f.line(150, 115, 230, 115)
f.line(330, 105, 430, 42).line(330, 125, 430, 192)
f.line(530, 42, 560, 42).line(530, 192, 560, 192)
f.table(20, 160, [["宛先", "次に渡す先"], ["192.168.1.0/24", "直接"], ["10.0.0.0/8", "ルータB"], ["それ以外", "ルータC"]], [120, 80], rh=20, cls="m")
f.text(20, 152, "ルータAのルーティングテーブル", "s", anchor="start")
f.save()
place("routing", "ルーティングテーブル", "routing", "ルーティングテーブルで次に渡す先を決める")

# ---- DNS の名前解決 ----
f = Fig("dns-resolve", 640, 260)
pc(f, 20, 110, "PC")
f.box(140, 105, 130, 44, "DNSキャッシュ", "ac", size=12, sub="サーバ")
srv = [("ルート", 30), ("jp の DNS", 105), ("example.jp の DNS", 180)]
for t, y in srv:
    f.box(430, y, 190, 44, t, "bx", size=13)
f.arrow(76, 120, 140, 120, "① 聞く", loff=(0, -12))
f.arrow(140, 140, 76, 140, "⑧ IPアドレス", loff=(0, 14))
for i, (t, y) in enumerate(srv):
    f.arrow(270, 118 + (i - 1) * 6, 430, y + 15, "②④⑥"[i], lpos=0.55, loff=(0, -9))
    f.arrow(430, y + 30, 270, 128 + (i - 1) * 6, None)
f.text(525, 85, "③ jp に聞いて", "s")
f.text(525, 160, "⑤ example.jp に聞いて", "s")
f.text(525, 240, "⑦ IPアドレスは ○○", "s")
f.text(205, 200, "上から順にたどる\n答えは覚えておく", "s")
f.save()
place("dns", "名前解決のしくみ", "dns-resolve", "www.example.jp の名前解決")

# ---- メールのプロトコル ----
f = Fig("mail-protocols", 640, 170)
pc(f, 20, 70, "送信者")
f.box(160, 60, 120, 54, "送信側の", "bx", sub="メールサーバ")
f.box(360, 60, 120, 54, "受信側の", "bx", sub="メールサーバ")
pc(f, 564, 70, "受信者")
f.arrow(76, 87, 160, 87, "SMTP", lcls="m b")
f.arrow(280, 87, 360, 87, "SMTP", lcls="m b")
f.arrow(480, 87, 564, 87, "POP3", lcls="m b", loff=(0, -12))
f.text(522, 112, "IMAP", "m b")
f.text(220, 145, "送る・転送する：SMTP", "s")
f.text(470, 145, "受け取る：POP3（手元へ）／IMAP（サーバに置く）", "s", size=11)
f.save()
place("dns", "電子メールのプロトコル", "mail-protocols", "電子メールが届くまでのプロトコル")

# ---- Cookie ----
f = Fig("cookie", 640, 220)
f.box(20, 20, 140, 180, "ブラウザ", "bx", cls="b")
f.box(480, 20, 140, 180, "Webサーバ", "bx", cls="b")
f.arrow(160, 50, 480, 50, "① ログイン（ID・パスワード）", loff=(0, -11))
f.arrow(480, 90, 160, 90, "② Set-Cookie: セッションID＝abc", loff=(0, -11), cls="gr", lcls="g")
f.box(40, 120, 100, 30, "abc を保存", "ac", size=12)
f.arrow(160, 160, 480, 160, "③ 次のアクセスで Cookie: abc を送る", loff=(0, -11), cls="gr")
f.text(550, 185, "abc の人＝ログイン済み", "s")
f.save()
place("web-protocol", "Cookie とセッション", "cookie", "Cookie でログイン状態を続ける")

# ---- CIA ----
f = Fig("cia-triangle", 640, 255)
A, B, C = (320, 20), (130, 215), (510, 215)
f.poly([A, B, C], "ac", closed=True)
f.text(320, 145, "情報セキュリティ", "b")
f.circle(320, 40, 0)
f.text(320, 55, "機密性", "b")
f.text(320, 75, "Confidentiality", "s")
f.text(195, 195, "完全性", "b")
f.text(195, 177, "Integrity", "s")
f.text(445, 195, "可用性", "b")
f.text(445, 177, "Availability", "s")
f.text(120, 60, "許可された人だけが\n見られる", "s", anchor="end")
f.text(190, 238, "正確で改ざんされていない", "s")
f.text(450, 238, "使いたいときに使える", "s")
f.save()
place("security-cia", "情報セキュリティの3要素（CIA）", "cia-triangle", "情報セキュリティの3要素")

# ---- ハッシュ関数 ----
f = Fig("hash-func", 640, 225)
ins = [("つきの", "pl"), ("つきの。", "wn"), ("長い長い文書…（1GB）", "pl")]
outs = ["3a7f…c21e", "b90d…04a8", "e52c…7b13"]
for i, ((t, k), o) in enumerate(zip(ins, outs)):
    y = 20 + i * 66
    f.box(20, y, 180, 40, t, k, size=13)
    f.arrow(200, y + 20, 260, y + 20)
    f.box(260, y, 120, 40, "ハッシュ関数", "ac", size=12)
    f.arrow(380, y + 20, 440, y + 20)
    f.box(440, y, 180, 40, o, "pl", cls="m")
f.text(110, 212, "長さはばらばら", "s")
f.text(530, 212, "いつも同じ長さ（例：256ビット）", "s")
f.text(530, 73, "1文字ちがうだけでまったく別の値", "s", size=11)
f.save()
place("hash", "ハッシュ関数とは", "hash-func", "ハッシュ関数の性質")

# ---- 共通鍵と公開鍵 ----
f = Fig("crypto-keys-flow", 640, 250)
def flow(y, title, k1, k2, kind1, kind2):
    f.text(20, y, title, "b", anchor="start", size=13)
    f.box(20, y + 15, 90, 40, "平文", "pl")
    f.arrow(110, y + 35, 180, y + 35)
    f.box(180, y + 15, 80, 40, "暗号化", "bx", size=13)
    f.box(185, y + 62, 70, 26, k1, kind1, size=11)
    f.arrow(260, y + 35, 330, y + 35)
    f.box(330, y + 15, 100, 40, "暗号文", "wn")
    f.arrow(430, y + 35, 480, y + 35)
    f.box(480, y + 15, 70, 40, "復号", "bx", size=13)
    f.box(470, y + 62, 90, 26, k2, kind2, size=11)
    f.arrow(550, y + 35, 580, y + 35)
    f.box(580, y + 15, 50, 40, "平文", "pl", size=12)
flow(15, "共通鍵暗号：同じ鍵で暗号化・復号（速い）", "共通鍵", "共通鍵", "ac", "ac")
flow(135, "公開鍵暗号：受け取る人の鍵ペアを使う", "受信者の公開鍵", "受信者の秘密鍵", "pl", "ac")
f.save()
place("crypto", "共通鍵暗号と公開鍵暗号", "crypto-keys-flow", "共通鍵暗号と公開鍵暗号")

# ---- ハイブリッド暗号 ----
f = Fig("hybrid-crypto", 640, 210)
f.box(20, 30, 120, 44, "データ本体", "pl")
f.arrow(140, 52, 290, 52, "共通鍵で暗号化", loff=(0, -11))
f.box(290, 30, 150, 44, "暗号化したデータ", "wn", size=13)
f.box(20, 120, 120, 44, "共通鍵", "ac")
f.arrow(140, 142, 290, 142, "相手の公開鍵で暗号化", loff=(0, -11))
f.box(290, 120, 150, 44, "暗号化した共通鍵", "wn", size=13)
f.arrow(440, 52, 490, 85)
f.arrow(440, 142, 490, 112)
f.box(490, 75, 130, 46, "相手に送る", "bx")
f.text(555, 140, "相手は秘密鍵で\n共通鍵を取り出す", "s")
f.text(320, 195, "大きなデータは速い共通鍵暗号、鍵の受け渡しは公開鍵暗号", "s")
f.save()
place("crypto", "ハイブリッド暗号", "hybrid-crypto", "ハイブリッド暗号（TLS などで使われる）")

# ---- デジタル署名 ----
f = Fig("signature-flow", 640, 280)
f.text(150, 16, "送信者", "b")
f.text(490, 16, "受信者", "b")
f.line(320, 10, 320, 270, "ln mu d")
f.box(20, 35, 110, 40, "データ", "pl")
f.arrow(130, 55, 170, 55, None)
f.box(170, 35, 120, 40, "ハッシュ値", "bx", size=13)
f.arrow(230, 75, 230, 115, "送信者の秘密鍵で", loff=(-62, 0))
f.box(170, 115, 120, 40, "署名", "ac", cls="b")
f.arrow(130, 55, 130, 55)
f.parrow([(75, 75), (75, 200), (350, 200)])
f.parrow([(230, 155), (230, 175), (350, 175)])
f.text(110, 215, "データと署名をいっしょに送る", "s")
f.box(350, 160, 100, 30, "署名", "ac", size=12)
f.box(350, 190, 100, 30, "データ", "pl", size=12)
f.arrow(450, 175, 500, 120)
f.text(420, 128, "送信者の公開鍵で", "s")
f.box(500, 85, 120, 36, "ハッシュ値", "bx", size=13)
f.arrow(450, 205, 500, 240, "計算", loff=(20, -8))
f.box(500, 225, 120, 36, "ハッシュ値", "bx", size=13)
f.text(560, 172, "一致すれば\n本人・改ざんなし", "g", size=12)
f.save()
place("signature", "デジタル署名のしくみ", "signature-flow", "デジタル署名の作成と検証")

# ---- 認証の3要素 ----
f = Fig("auth-factors", 640, 190)
items = [("知識", "知っているもの", "パスワード・PIN・秘密の質問"), ("所持", "持っているもの", "ICカード・スマートフォン"), ("生体", "本人の体の特徴", "指紋・顔・静脈")]
for i, (t, a, b) in enumerate(items):
    x = 20 + i * 210
    f.box(x, 20, 190, 110, "", "ac" if i == 1 else "bx")
    f.text(x + 95, 48, t, "b", size=18)
    f.text(x + 95, 78, a)
    f.text(x + 95, 105, b, "s")
f.text(320, 160, "ちがう要素を2つ以上組み合わせる ＝ 多要素認証", "g")
f.text(320, 182, "（パスワード＋秘密の質問は、どちらも知識なので多要素ではない）", "s")
f.save()
place("auth", "認証の3要素", "auth-factors", "認証の3要素")

# ---- DMZ ----
f = Fig("dmz-zones", 640, 250)
f.box(20, 95, 120, 54, "インターネット", "bx")
f.box(220, 85, 110, 74, "ファイア", "wn", cls="b", sub="ウォール")
f.box(410, 20, 210, 90, "", "ac", rx=10)
f.text(515, 38, "DMZ", "b")
f.box(425, 55, 85, 40, "Web", "pl", size=12).box(520, 55, 85, 40, "メール", "pl", size=12)
f.box(410, 140, 210, 90, "", "bx", rx=10)
f.text(515, 158, "内部LAN", "b")
f.box(425, 175, 85, 40, "社員のPC", "pl", size=12).box(520, 175, 85, 40, "業務サーバ", "pl", size=12)
f.arrow(140, 122, 220, 122, both=True)
f.arrow(330, 105, 410, 70, cls="gr")
f.text(300, 50, "公開サービスだけ通す", "g", size=13)
f.arrow(330, 140, 410, 180, cls="rd d")
f.text(300, 205, "外から内へは通さない", "r", size=13)
f.save()
place("network-security", "DMZ", "dmz-zones", "DMZ：公開サーバを内部LANと分けて置く")

# ---- PDCA ----
f = Fig("pdca", 640, 240)
cx, cy, R = 200, 120, 85
for i, (t, sub) in enumerate([("Plan", "計画"), ("Do", "実行"), ("Check", "評価"), ("Act", "改善")]):
    a = math.radians(-90 + i * 90 - 45 + 45)
    x, y = cx + R * math.cos(math.radians(-135 + i * 90)), cy + R * math.sin(math.radians(-135 + i * 90))
    f.circle(x, y, 40, "", "ac" if i == 0 else "bx")
    f.text(x, y - 8, t, "b")
    f.text(x, y + 12, sub, "s")
for i in range(4):
    a1, a2 = math.radians(-135 + i * 90 + 32), math.radians(-135 + i * 90 + 58)
    f.curve(cx + R * math.cos(a1), cy + R * math.sin(a1), cx + (R + 25) * math.cos((a1 + a2) / 2), cy + (R + 25) * math.sin((a1 + a2) / 2), cx + R * math.cos(a2), cy + R * math.sin(a2), cls="gr")
f.text(420, 60, "方針を決め、リスクを評価する", "s", anchor="start")
f.text(420, 95, "対策を導入して運用", "s", anchor="start")
f.text(420, 130, "監視・測定し、内部監査する", "s", anchor="start")
f.text(420, 165, "問題を直し、改善する", "s", anchor="start")
for i, t in enumerate(["P", "D", "C", "A"]):
    f.text(405, 60 + i * 35, t, "b m", anchor="end")
f.save()
place("isms", "ISMS（情報セキュリティマネジメントシステム）", "pdca", "ISMS の PDCAサイクル")

# ---- SQLインジェクション ----
f = Fig("sqli", 640, 210)
f.text(20, 18, "組み立てる SQL", "b", anchor="start", size=13)
f.box(20, 30, 600, 40, "", "pl", rx=3)
f.text(30, 50, "SELECT * FROM 会員 WHERE ID = '", "m", anchor="start", size=13)
f.box(318, 37, 128, 26, "", "wn", rx=3)
f.text(382, 50, "入力された値", "s")
f.text(452, 50, "'", "m", anchor="start", size=13)
f.text(20, 100, "' OR '1'='1 と入力されると…", "b", anchor="start", size=13)
f.box(20, 112, 600, 40, "", "ng", rx=3)
f.text(30, 132, "SELECT * FROM 会員 WHERE ID = '' OR '1'='1'", "m", anchor="start", size=13)
f.text(320, 175, "条件がいつも真になり、全員分のデータが取り出される", "r", size=13)
f.text(320, 198, "対策：プレースホルダで、入力を「値」としてだけ扱う", "g", size=13)
f.save()
place("attacks-tech", "SQLインジェクション", "sqli", "SQLインジェクションのしくみ")

# ---- V字モデル ----
f = Fig("v-model", 640, 280)
for i, t in enumerate(["要件定義", "外部設計", "内部設計"]):
    f.box(20 + i * 60, 20 + i * 62, 130, 40, t, "bx", size=13)
for i, t in enumerate(["システムテスト", "結合テスト", "単体テスト"]):
    f.box(490 - i * 60, 20 + i * 62, 130, 40, t, "ac", size=13)
f.box(255, 220, 130, 40, "プログラミング", "wn", size=13)
for i in range(3):
    f.arrow(150 + i * 60, 40 + i * 62, 490 - i * 60, 40 + i * 62, "確かめる", cls="d", lcls="s")
f.arrow(205, 184, 280, 220)
f.arrow(360, 220, 435, 184)
f.text(90, 245, "作る（上から下へ）", "s")
f.text(550, 245, "テスト（下から上へ）", "s")
f.save()
place("dev-process", "V字モデル", "v-model", "V字モデル：設計の各段階に、対応するテストがある")

# ---- クラスとインスタンス・継承 ----
f = Fig("oop-class", 640, 260)
def cls(x, y, name, attrs, ops, k="bx", w=170):
    f.box(x, y, w, 30, name, k, cls="b", rx=0)
    f.box(x, y + 30, w, 22 * len(attrs) + 8, "", "pl", rx=0)
    for i, a in enumerate(attrs):
        f.text(x + 10, y + 45 + i * 22, a, "m", anchor="start", size=12)
    oy = y + 38 + 22 * len(attrs)
    f.box(x, oy, w, 22 * len(ops) + 8, "", "pl", rx=0)
    for i, o in enumerate(ops):
        f.text(x + 10, oy + 15 + i * 22, o, "m", anchor="start", size=12)
cls(30, 20, "動物", ["名前"], ["鳴く()"], "ac")
cls(10, 170, "犬", [], ["鳴く() → ワン"], w=130)
cls(170, 170, "猫", [], ["鳴く() → ニャー"], w=130)
f.arrow(75, 170, 100, 128, cls="", lcls="s")
f.arrow(235, 170, 140, 128)
f.text(255, 140, "継承（汎化）", "s")
f.text(470, 20, "クラスとインスタンス", "b", size=13)
f.box(400, 40, 140, 44, "クラス：犬", "bx", sub="設計図")
for i, n in enumerate(["ポチ", "ハチ"]):
    f.box(380 + i * 120, 140, 100, 44, n, "pl", sub="インスタンス")
    f.arrow(470, 84, 430 + i * 120, 140, cls="d")
f.text(500, 215, "同じ「鳴く()」でも、クラスごとに\nふるまいが変わる ＝ ポリモーフィズム", "s")
f.save()
place("oop", "オブジェクト指向の3つの特徴", "oop-class", "クラス・インスタンス・継承")

# ---- ブラックボックスとホワイトボックス ----
f = Fig("test-box", 640, 200)
f.text(160, 18, "ブラックボックステスト", "b", size=13)
f.box(110, 50, 100, 80, "", "ng", rx=4)
f.text(160, 90, "中身は\n見ない", "s")
f.arrow(30, 90, 110, 90, "入力")
f.arrow(210, 90, 290, 90, "出力")
f.text(160, 160, "仕様どおりの出力か\n同値分割・限界値分析", "s")
f.text(480, 18, "ホワイトボックステスト", "b", size=13)
f.box(420, 40, 120, 100, "", "pl", rx=4)
f.circle(480, 60, 10, "", "bx")
f.poly([(480, 70), (450, 95), (480, 120)], "ln gr")
f.poly([(480, 70), (510, 95), (480, 120)], "ln gr")
f.circle(480, 128, 6, "", "bx")
f.arrow(350, 90, 420, 90, "入力")
f.arrow(540, 90, 610, 90, "出力")
f.text(480, 160, "プログラムの中の道筋を通す\n命令網羅・判定条件網羅", "s")
f.save()
place("testing", "ブラックボックステストとホワイトボックステスト", "test-box", "ブラックボックステストとホワイトボックステスト")

# ---- スクラム ----
f = Fig("scrum", 640, 220)
f.box(20, 80, 130, 60, "プロダクト", "bx", sub="バックログ")
f.arrow(150, 110, 200, 110)
f.box(200, 80, 120, 60, "スプリント", "wn", sub="バックログ")
f.arrow(320, 110, 370, 110)
cx, cy = 450, 110
f.circle(cx, cy, 70, "", "ac")
f.text(cx, cy - 10, "スプリント", "b")
f.text(cx, cy + 12, "1〜4週間", "s")
f.curve(cx + 40, cy - 75, cx + 110, cy - 60, cx + 80, cy - 5, lpt=(cx + 125, cy - 75), label="毎日：デイリースクラム")
f.arrow(520, 110, 560, 110)
f.box(560, 85, 70, 50, "動く", "pl", sub="成果物")
f.text(450, 205, "レビュー・ふりかえりをして、次のスプリントへ", "s")
f.save()
place("agile", "スクラム", "scrum", "スクラムの流れ")
