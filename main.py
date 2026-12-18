"""Draw one picture: a cat caught on a keyboard, denying everything."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (18, 24, 54); TEAL = (32, 178, 170); CREAM = (252, 244, 220)
ORANGE = (244, 150, 52); ORANGE_D = (214, 112, 32); PINK = (250, 170, 180)
INK = (38, 32, 48); WHITE = (255, 255, 255); GOLD = (250, 196, 64)

def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()

def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img, "RGBA")
    # wall glow behind monitor
    d.ellipse([-220, -320, 1244, 620], fill=(38, 52, 110))
    # monitor
    d.rounded_rectangle([92, 56, 932, 470], 36, fill=(24, 30, 44), outline=TEAL, width=10)
    d.rounded_rectangle([124, 88, 900, 438], 22, fill=(210, 244, 238))
    # gibberish typed on screen
    lines = ["asdfghjkl;;;;;;", "qwertyuiop[]]]", "zxcvbnm,,,,,,,"]
    for i, t in enumerate(lines):
        d.text((168, 252 + i * 58), t, font=font(44), fill=(150, 185, 190))
    d.rounded_rectangle([150, 112, 874, 212], 18, fill=WHITE)
    d.text((512, 162), "IT WASN'T ME", font=font(68), fill=(200, 48, 64), anchor="mm")
    # desk
    d.rectangle([0, 760, W, H], fill=(92, 58, 40))
    d.rectangle([0, 760, W, 786], fill=(120, 78, 52))
    # cat body (sitting, centre)
    d.ellipse([272, 520, 752, 930], fill=ORANGE)
    d.ellipse([392, 620, 632, 920], fill=CREAM)  # belly
    # tail curling right
    d.arc([700, 640, 980, 940], start=300, end=120, fill=ORANGE_D, width=54)
    # ears
    d.polygon([(330, 470), (372, 300), (478, 408)], fill=ORANGE)
    d.polygon([(694, 470), (652, 300), (546, 408)], fill=ORANGE)
    d.polygon([(362, 440), (386, 352), (448, 410)], fill=PINK)
    d.polygon([(662, 440), (638, 352), (576, 410)], fill=PINK)
    # head
    d.ellipse([302, 372, 722, 740], fill=ORANGE)
    # forehead stripes
    for x in (452, 512, 572):
        d.line([(x, 392), (x, 448)], fill=ORANGE_D, width=16)
    # muzzle
    d.ellipse([402, 580, 622, 716], fill=CREAM)
    # huge innocent eyes, glancing sideways away from keyboard
    for cx in (428, 596):
        d.ellipse([cx - 62, 478, cx + 62, 602], fill=WHITE)
        d.ellipse([cx - 30, 506, cx + 30, 578], fill=INK)
        d.ellipse([cx - 18, 514, cx + 6, 540], fill=WHITE)
    # raised brows
    d.arc([372, 448, 484, 512], start=200, end=330, fill=INK, width=10)
    d.arc([540, 448, 652, 512], start=210, end=340, fill=INK, width=10)
    # nose + small denying mouth
    d.polygon([(488, 612), (536, 612), (512, 640)], fill=(224, 84, 104))
    d.arc([466, 626, 512, 664], start=20, end=150, fill=INK, width=8)
    d.arc([512, 626, 558, 664], start=30, end=160, fill=INK, width=8)
    # whiskers
    for y, dy in [(612, -18), (640, 0), (668, 18)]:
        d.line([(398, y), (262, y + dy)], fill=CREAM, width=7)
        d.line([(626, y), (762, y + dy)], fill=CREAM, width=7)
    # raised denying paw (left, palm out)
    d.line([(340, 700), (196, 560)], fill=ORANGE, width=92)
    d.ellipse([118, 452, 274, 608], fill=ORANGE)
    d.ellipse([158, 512, 234, 588], fill=PINK)
    for cx, cy in [(150, 486), (196, 466), (242, 486)]:
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=PINK)
    # keyboard foreground, paw planted on it
    d.rounded_rectangle([70, 806, 954, 990], 30, fill=(34, 40, 58), outline=TEAL, width=8)
    for r in range(3):
        for c in range(10):
            x = 108 + c * 82; y = 834 + r * 50
            col = GOLD if (r, c) in [(1, 7), (1, 8)] else (74, 86, 112)
            d.rounded_rectangle([x, y, x + 64, y + 36], 8, fill=col)
    # planted paw pressing gold keys
    d.line([(668, 720), (742, 862)], fill=ORANGE, width=96)
    d.ellipse([662, 806, 842, 946], fill=ORANGE, outline=CREAM, width=10)
    for cx in (700, 752, 804):
        d.line([(cx, 838), (cx, 892)], fill=ORANGE_D, width=10)
    # motion lines by pressed keys
    for x, y in [(640, 800), (868, 796), (756, 768)]:
        d.line([(x, y), (x, y - 34)], fill=GOLD, width=10)
    out = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    img.save(path, optimize=True)
    assert os.path.getsize(path) <= 1048576

if __name__ == "__main__":
    main()
