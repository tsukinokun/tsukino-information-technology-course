# SNS共有用の画像 public/images/og.png（1200×630）を作る。
# 先生の絵（public/images/tsukino.png）を差し替えたら `python scripts/og.py` で作り直す。
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG, RACK, PANEL = "#0f1526", "#172039", "#121a30"
LINE, LED, AMBER, TEXT, MUTED = "#2d3a5e", "#3ddc84", "#e0a83a", "#e8e9f0", "#a3a9bd"
F = "C:/Windows/Fonts/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)

# サーバーラックの縦板とLED
for x in range(0, W, 80):
    d.rectangle([x + 4, 0, x + 76, H], fill=RACK)
    for y in range(40, H, 70):
        d.rectangle([x + 14, y, x + 66, y + 4], fill=LINE)
        d.ellipse([x + 60, y + 18, x + 65, y + 23], fill=LED if (x // 80 + y // 70) % 3 else AMBER)
d.rectangle([0, 0, W, 10], fill=LED)
d.rectangle([0, H - 10, W, H], fill=LED)

# 看板
d.rectangle([40, 60, 760, 560], fill=PANEL, outline=LED, width=3)
d.ellipse([82, 100, 98, 116], fill=LED)
d.text((110, 92), "第1サーバールーム　稼働中", font=font("YuGothB.ttc", 26), fill=LED)
d.text((80, 140), "つきの。情報講座", font=font("YuGothB.ttc", 74), fill=TEXT)
d.text((84, 238), "TSUKINO IT SCHOOL", font=font("consola.ttf", 26), fill=AMBER)
d.text((80, 300), "ゼロから、", font=font("YuGothB.ttc", 44), fill=TEXT)
d.text((80, 356), "基本情報技術者試験 合格まで。", font=font("YuGothB.ttc", 44), fill=AMBER)
d.text((80, 446), "エンジニアのつきの。先生と学ぶ 基本150回＋高度80回", font=font("YuGothM.ttc", 26), fill=MUTED)
d.text((80, 490), "アルゴリズム・擬似言語・図解・図解カード", font=font("YuGothM.ttc", 26), fill=MUTED)

# 先生
t = Image.open("public/images/tsukino.png").convert("RGBA")
h = 580
t = t.resize((round(t.width * h / t.height), h), Image.LANCZOS)
im.paste(t, (1000 - t.width // 2, H - 10 - h), t)

im.save("public/images/og.png", optimize=True)
print("og.png", im.size)
