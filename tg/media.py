"""Telegram media for the bot: app photo + demo GIF (640x360) and bot avatar (640x640).

python tg/media.py  ->  writes to tg/media/ (and copies to the Desktop folder illyria-telegram)
"""
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "web" / "img"
FONTS = ROOT / "design" / "source" / "fonts"
OUT = ROOT / "tg" / "media"
DESK = Path.home() / "OneDrive" / "Рабочий стол" / "illyria-telegram"  # the real Desktop on this PC

NIGHT, GOLD, PALE, MUTE = (15, 20, 48), (226, 189, 102), (246, 227, 161), (185, 169, 143)
TITLE = ImageFont.truetype(str(FONTS / "caesar-dressing.ttf"), 62)
LABEL = ImageFont.truetype(str(FONTS / "marcellus.ttf"), 22)
SMALL = ImageFont.truetype(str(FONTS / "marcellus.ttf"), 19)

# card, caption under it
SCENES = [
    ("card-e003-fleet-liburna", "Build a fleet"),
    ("card-e012-bumper-crop", "Feed your city"),
    ("card-e002-pirates", "Beat off the pirates"),
    ("card-e007-priest-omens", "Read the omens"),
    ("card-e014-great-vintage", "Trade wine and oil"),
    ("card-h03-tiberius-dies", "Survive the emperors"),
]


def ctext(d, y, text, font, fill, w):
    d.text(((w - d.textlength(text, font=font)) / 2, y), text, fill=fill, font=font)


def frame(card, caption, w=640, h=360):
    im = Image.new("RGB", (w, h), NIGHT)
    d = ImageDraw.Draw(im)
    ctext(d, 14, "ILLYRIA", TITLE, GOLD, w)
    ctext(d, 86, "AD 30  ·  THE GOVERNOR", LABEL, PALE, w)
    art = Image.open(IMG / f"{card}.webp").convert("RGB")
    art.thumbnail((w - 80, h - 170))
    im.paste(art, ((w - art.width) // 2, 124))
    if caption:
        ctext(d, h - 36, caption, SMALL, MUTE, w)
    d.rectangle((0, 0, w - 1, h - 1), outline=GOLD, width=3)
    return im


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    frame("card-e003-fleet-liburna", "Govern Roman Acruvium on the Adriatic").save(OUT / "app-photo-640x360.png")

    frames, durs = [], []
    for i, (card, cap) in enumerate(SCENES):
        a = frame(card, cap)
        b = frame(*SCENES[(i + 1) % len(SCENES)])
        frames.append(a); durs.append(1800)
        for t in (0.25, 0.5, 0.75):                       # short cross-fade
            frames.append(Image.blend(a, b, t)); durs.append(90)
    pal = [f.quantize(colors=128, method=Image.Quantize.MEDIANCUT) for f in frames]
    pal[0].save(OUT / "app-demo-640x360.gif", save_all=True, append_images=pal[1:],
                duration=durs, loop=0, optimize=True)

    # bot avatar: Telegram crops to a circle, keep it centred
    s = 640
    av = Image.new("RGB", (s, s), NIGHT)
    d = ImageDraw.Draw(av)
    art = Image.open(IMG / "card-e003-fleet-liburna.webp").convert("RGB")
    art.thumbnail((440, 240))
    av.paste(art, ((s - art.width) // 2, 300))
    big = ImageFont.truetype(str(FONTS / "caesar-dressing.ttf"), 96)
    ctext(d, 150, "ILLYRIA", big, GOLD, s)
    ctext(d, 262, "AD 30", LABEL, PALE, s)
    av.save(OUT / "bot-avatar-640.png")

    DESK.mkdir(parents=True, exist_ok=True)
    for f in OUT.iterdir():
        shutil.copy2(f, DESK / f.name)
        print(f.name, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
