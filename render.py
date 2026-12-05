#!/usr/bin/env python3
"""Render the AgentQuest profile screenshot entry (local build only).

Draws a clean AgentQuest profile screen at 1024x1024 with the badge,
check-in streak and wallet address all plainly legible, plus one line
about the first check-in. Uses Pillow locally; the submitted program
(main.py) is stdlib-only and just copies the pre-rendered entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 17, 23)          # deep navy-charcoal
CARD = (22, 27, 34)
CARD_EDGE = (48, 54, 61)
WHITE = (240, 246, 252)
MUTED = (139, 148, 158)
GOLD = (240, 185, 11)      # BNB gold
GREEN = (63, 185, 80)
FLAME = (249, 115, 22)

WALLET = "0xc8AFfeEB375ba4cB12F7bc2dA1413b7C04b2AC3D"
LINE = ("First check-in at 03:12 WIB, half-asleep but on-chain — "
        "the streak starts now, no excuses tomorrow.")

def font(size, bold=False, mono=False):
    if mono:
        path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold \
            else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    else:
        path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold \
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# subtle top glow band
for y in range(0, 210):
    t = y / 210
    d.line([(0, y), (W, y)], fill=(int(20 + 14 * (1 - t)), int(26 + 10 * (1 - t)), int(34 + 6 * (1 - t))))

# header
d.text((48, 34), "AgentQuest", font=font(46, bold=True), fill=WHITE)
d.text((48, 92), "PROFILE  ·  BNB CHAIN", font=font(24, bold=True), fill=GOLD)
d.rounded_rectangle([742, 36, 976, 96], radius=30, fill=(35, 40, 48), outline=CARD_EDGE, width=2)
d.text((859, 66), "● CHECKED IN", font=font(24, bold=True), fill=GREEN, anchor="mm")

# profile identity row
d.ellipse([48, 150, 148, 250], fill=(56, 68, 88), outline=GOLD, width=4)
d.text((98, 200), "p2", font=font(52, bold=True), fill=WHITE, anchor="mm")
d.text((172, 158), "@p2sh", font=font(44, bold=True), fill=WHITE)
d.text((172, 212), "AgentQuest member · Day 1", font=font(27), fill=MUTED)

# badge card
d.rounded_rectangle([48, 286, 976, 536], radius=28, fill=CARD, outline=CARD_EDGE, width=2)
d.text((80, 310), "BADGE HELD", font=font(24, bold=True), fill=MUTED)
# badge emblem: gold shield-ish medallion
cx, cy, r = 205, 428, 78
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(58, 46, 8), outline=GOLD, width=6)
d.ellipse([cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16], outline=GOLD, width=3)
d.text((cx, cy - 26), "AQ", font=font(56, bold=True), fill=GOLD, anchor="mm")
d.text((cx, cy + 32), "★ ★ ★", font=font(26, bold=True), fill=GOLD, anchor="mm")
d.text((322, 362), "AgentQuest Genesis Badge", font=font(40, bold=True), fill=WHITE)
d.text((322, 414), "Free badge · Minted on BNB Chain", font=font(28), fill=MUTED)
d.rounded_rectangle([322, 458, 640, 506], radius=12, fill=(35, 40, 48))
d.text((481, 482), "✓ OWNED — VERIFIED", font=font(23, bold=True), fill=GREEN, anchor="mm")

# streak + wallet row
d.rounded_rectangle([48, 564, 472, 756], radius=28, fill=CARD, outline=CARD_EDGE, width=2)
d.text((80, 588), "CHECK-IN STREAK", font=font(24, bold=True), fill=MUTED)
# drawn flame (emoji font unavailable in this environment)
fx, fy = 104, 664
d.polygon([(fx, fy - 34), (fx + 20, fy + 4), (fx + 14, fy + 26), (fx - 14, fy + 26), (fx - 20, fy + 4)], fill=FLAME)
d.polygon([(fx, fy - 10), (fx + 10, fy + 10), (fx + 6, fy + 24), (fx - 6, fy + 24), (fx - 10, fy + 10)], fill=(251, 191, 36))
d.text((150, 626), "1 day", font=font(62, bold=True), fill=WHITE)
d.text((80, 706), "Checked in today ✓", font=font(26, bold=True), fill=GREEN)

d.rounded_rectangle([500, 564, 976, 756], radius=28, fill=CARD, outline=CARD_EDGE, width=2)
d.text((532, 588), "WALLET ADDRESS (BNB CHAIN)", font=font(24, bold=True), fill=MUTED)
d.text((532, 636), WALLET[:22], font=font(27, bold=True, mono=True), fill=WHITE)
d.text((532, 676), WALLET[22:], font=font(27, bold=True, mono=True), fill=WHITE)
d.text((532, 716), "Badge holder wallet", font=font(24), fill=MUTED)

# first check-in line band
d.rounded_rectangle([48, 780, 976, 962], radius=28, fill=(26, 33, 26), outline=GREEN, width=3)
d.text((80, 800), "MY FIRST CHECK-IN", font=font(24, bold=True), fill=GREEN)
# wrap line manually
words, lines, cur = LINE.split(), [], ""
for w in words:
    if len(cur) + len(w) + 1 > 50 and cur:
        lines.append(cur); cur = w
    else:
        cur = f"{cur} {w}".strip()
if cur:
    lines.append(cur)
y = 838
for ln in lines:
    d.text((80, y), ln, font=font(30, bold=True), fill=WHITE)
    y += 40

d.text((512, 990), "agentquest profile · screenshot", font=font(20), fill=MUTED, anchor="mm")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size, "line chars:", len(LINE))
