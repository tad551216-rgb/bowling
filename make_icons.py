#!/usr/bin/env python3
# つくる手帖「方眼ボウリング」アイコン生成
from PIL import Image, ImageDraw

PAPER  = (251, 247, 238)   # クリーム地
GRID   = (215, 222, 232)   # 方眼の罫線
INK    = (39, 64, 107)     # 藍インク
VERMIL = (217, 72, 59)     # 朱

def make_icon(size, pad_ratio, dogear=True, fname=None):
    """pad_ratio: 余白率（マスク用は大きめ）"""
    SS = 4
    S = size * SS
    img = Image.new("RGB", (S, S), PAPER)
    d = ImageDraw.Draw(img)

    # 方眼
    step = max(2, S // 16)
    for gx in range(0, S + 1, step):
        d.line([(gx, 0), (gx, S)], fill=GRID, width=max(1, SS // 2))
    for gy in range(0, S + 1, step):
        d.line([(0, gy), (S, gy)], fill=GRID, width=max(1, SS // 2))
    # 左の朱マージン線（ノートらしさ）
    mx = int(S * 0.115)
    d.line([(mx, 0), (mx, S)], fill=(231, 197, 191), width=max(2, SS))

    # モチーフ描画域
    avail = S * (1 - pad_ratio * 2)
    cx = S / 2
    top = (S - avail) / 2

    # ピン三角（上から 3-2-1、ゲームの俯瞰ビューそのまま）
    pin_r = avail * 0.085
    gap = pin_r * 3.0
    rows = [3, 2, 1]
    y = top + pin_r * 1.4
    outline_w = max(2, int(S * 0.010))
    ring_w = max(2, int(S * 0.008))
    for n in rows:
        for i in range(n):
            px = cx + (i - (n - 1) / 2) * gap
            d.ellipse([px - pin_r, y - pin_r, px + pin_r, y + pin_r],
                      fill=(255, 255, 255), outline=INK, width=outline_w)
            rr = pin_r * 0.55
            d.ellipse([px - rr, y - rr, px + rr, y + rr],
                      outline=VERMIL, width=ring_w)
        y += gap * 0.87

    # 藍のボール（下中央）＋フィンガーホール
    ball_r = avail * 0.19
    by = top + avail - ball_r * 1.05
    d.ellipse([cx - ball_r, by - ball_r, cx + ball_r, by + ball_r], fill=INK)
    hr = ball_r * 0.14
    for hx, hy in [(-0.18, -0.30), (0.20, -0.30), (0.01, -0.02)]:
        hcx, hcy = cx + ball_r * hx, by + ball_r * hy
        d.ellipse([hcx - hr, hcy - hr, hcx + hr, hcy + hr], fill=PAPER)

    # 朱の進行ライン（ボールとピンの間・破線）
    ly0 = by - ball_r - avail * 0.03
    ly1 = y - gap * 0.87 + pin_r + avail * 0.03
    dash = S * 0.03
    yy = ly0
    lw = max(3, int(S * 0.012))
    while yy > ly1:
        d.line([(cx, yy), (cx, max(yy - dash, ly1))], fill=VERMIL, width=lw)
        yy -= dash * 1.8

    # ページの角折れ（手帖の符丁）
    if dogear:
        fold = int(S * 0.16)
        d.polygon([(S - fold, 0), (S, 0), (S, fold)], fill=(239, 232, 216))
        d.line([(S - fold, 0), (S, fold)], fill=GRID, width=max(1, SS))

    img = img.resize((size, size), Image.LANCZOS)
    if fname:
        img.save(fname)
    return img

# 通常アイコン（余白少なめ）
make_icon(192, 0.16, fname="icon-192.png")
make_icon(512, 0.16, fname="icon-512.png")
# マスカブル（セーフゾーン確保＝余白多め、角折れなし）
make_icon(512, 0.26, dogear=False, fname="icon-maskable-512.png")
# iOS用（余白少し）
make_icon(180, 0.14, fname="apple-touch-icon.png")
# favicon
make_icon(32, 0.10, dogear=False, fname="favicon-32.png")
make_icon(16, 0.06, dogear=False, fname="favicon-16.png")

print("icons generated")
