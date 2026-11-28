#!/usr/bin/env python3
"""Generate branded Pinterest pins (1000x1500) and favicon PNGs.

Run from anywhere:

    python3 scripts/build_pin_images.py

Pins are flat brand graphics (no stock photos). Add a new entry to PINS
when you add a post, then point the post's image.path at the PNG.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PIN_DIR = ROOT / "assets" / "images" / "pins"
IMAGE_DIR = ROOT / "assets" / "images"

GREEN = (47, 93, 80)
CREAM = (244, 239, 230)
GOLD = (242, 196, 109)
INK = (28, 40, 36)

SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

PINS = [
    {
        "file": "calorie-deficit-google-sheets.png",
        "kicker": "CALORIE TRACKING",
        "title": "How to track a calorie deficit in Google Sheets",
        "subtitle": "Columns, daily totals, and a weekly average.",
        "mark": 2,
    },
    {
        "file": "body-measurements.png",
        "kicker": "MEASUREMENTS",
        "title": "How to take body measurements for progress",
        "subtitle": "Same tape, same landmarks, a log you can compare.",
        "mark": 4,
    },
    {
        "file": "scale-is-not-the-only-metric.png",
        "kicker": "PROGRESS",
        "title": "Why the scale is not the only progress metric",
        "subtitle": "What else to write down when weight jumps around.",
        "mark": 1,
    },
    {
        "file": "grocery-budget-beginners.png",
        "kicker": "GROCERY BUDGET",
        "title": "Grocery budget tracking for beginners",
        "subtitle": "A ceiling, a few categories, and a weekly gap.",
        "mark": 3,
    },
    {
        "file": "meal-cost-per-serving.png",
        "kicker": "MEAL COST",
        "title": "How to calculate meal cost per serving",
        "subtitle": "Partial packages, real portions, one formula.",
        "mark": 5,
    },
    {
        "file": "habit-tracker-ideas.png",
        "kicker": "HABITS",
        "title": "Habit tracker ideas for fitness",
        "subtitle": "Three to five habits you can mark in seconds.",
        "mark": 6,
    },
    {
        "file": "workout-log-prs.png",
        "kicker": "WORKOUT LOG",
        "title": "How to log workouts and track PRs",
        "subtitle": "Working sets, real records, a month you can read.",
        "mark": 0,
    },
    {
        "file": "printable-vs-digital.png",
        "kicker": "PAPER OR SHEET",
        "title": "Printable vs digital trackers",
        "subtitle": "Pick the format you will still open next month.",
        "mark": 7,
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, face, max_width):
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = word if not current else f"{current} {word}"
        if draw.textlength(trial, font=face) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit_title(draw, text, max_width, max_lines=5):
    for size in range(78, 46, -2):
        face = font(SERIF_BOLD, size)
        lines = wrap(draw, text, face, max_width)
        if len(lines) <= max_lines:
            return face, lines, int(size * 1.18)
    face = font(SERIF_BOLD, 46)
    return face, wrap(draw, text, face, max_width), 54


def draw_tracked(draw, text, y, face, fill, tracking, canvas_w):
    widths = [draw.textlength(ch, font=face) + tracking for ch in text]
    total = sum(widths) - tracking
    x = (canvas_w - total) / 2
    for ch, width in zip(text, widths):
        draw.text((x, y), ch, font=face, fill=fill)
        x += width


def draw_centered(draw, text, y, face, fill, canvas_w):
    width = draw.textlength(text, font=face)
    draw.text(((canvas_w - width) / 2, y), text, font=face, fill=fill)


def monogram(size):
    img = Image.new("RGB", (size, size), GREEN)
    draw = ImageDraw.Draw(img)
    border = max(2, size // 16)
    inset = max(2, size // 14)
    draw.rectangle(
        [inset, inset, size - 1 - inset, size - 1 - inset],
        outline=GOLD,
        width=border,
    )
    face = font(SERIF_BOLD, int(size * 0.40))
    text = "FB"
    box = draw.textbbox((0, 0), text, font=face)
    tw, th = box[2] - box[0], box[3] - box[1]
    x = (size - tw) / 2 - box[0]
    y = (size - th) / 2 - box[1] - size * 0.02
    draw.text((x, y), text, font=face, fill=CREAM)
    return img


def draw_grid(draw, origin_x, origin_y, highlight):
    cell = 36
    gap = 10
    cols, rows = 8, 2
    for r in range(rows):
        for c in range(cols):
            x = origin_x + c * (cell + gap)
            y = origin_y + r * (cell + gap)
            index = r * cols + c
            if index == highlight:
                draw.rectangle([x, y, x + cell, y + cell], fill=GOLD)
            elif index < highlight:
                draw.rectangle([x, y, x + cell, y + cell], outline=GREEN, width=3)
            else:
                draw.rectangle([x, y, x + cell, y + cell], outline=GREEN, width=2)


def build_pin(spec):
    width, height = 1000, 1500
    img = Image.new("RGB", (width, height), CREAM)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, width, 280], fill=GREEN)
    draw.rectangle([0, 280, width, 298], fill=GOLD)

    badge = monogram(132)
    img.paste(badge, ((width - 132) // 2, 48))
    brand = font(SANS_BOLD, 28)
    draw_tracked(draw, "FITBUDGETPRINTS", 198, brand, CREAM, 3, width)

    kicker = font(SANS_BOLD, 26)
    draw_tracked(draw, spec["kicker"], 360, kicker, GREEN, 4, width)

    title_face, lines, leading = fit_title(draw, spec["title"], 820)
    y = 430
    for line in lines:
        draw_centered(draw, line, y, title_face, INK, width)
        y += leading

    y += 18
    rule_w = 120
    draw.rectangle([(width - rule_w) // 2, y, (width + rule_w) // 2, y + 6], fill=GOLD)
    y += 36
    sub_face = font(SERIF, 32)
    for line in wrap(draw, spec["subtitle"], sub_face, 760):
        draw_centered(draw, line, y, sub_face, GREEN, width)
        y += 44

    grid_w = 8 * 36 + 7 * 10
    grid_h = 2 * 36 + 10
    gap_top = y + 48
    gap_bottom = 1270
    grid_top = gap_top + max(0, (gap_bottom - gap_top - grid_h) // 2)
    draw_grid(draw, (width - grid_w) // 2, grid_top, spec["mark"])

    draw.rectangle([0, 1322, width, 1340], fill=GOLD)
    draw.rectangle([0, 1340, width, height], fill=GREEN)
    footer = font(SANS, 26)
    draw_centered(draw, "A practical tracking guide", 1395, footer, CREAM, width)
    small = font(SANS_BOLD, 22)
    draw_centered(draw, "GOOGLE SHEETS  +  PRINTABLE PDF", 1440, small, GOLD, width)

    path = PIN_DIR / spec["file"]
    img.save(path, "PNG", optimize=True)
    return path


def build_social():
    width, height = 1200, 630
    img = Image.new("RGB", (width, height), CREAM)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, 28, height], fill=GOLD)
    draw.rectangle([28, 0, 430, height], fill=GREEN)
    badge = monogram(180)
    img.paste(badge, (28 + (402 - 180) // 2, 150))
    text = "FITBUDGETPRINTS"
    face = font(SANS_BOLD, 22)
    widths = [draw.textlength(ch, font=face) + 2 for ch in text]
    total = sum(widths) - 2
    x = 28 + (402 - total) / 2
    for ch, wch in zip(text, widths):
        draw.text((x, 390), ch, font=face, fill=CREAM)
        x += wch

    title = font(SERIF_BOLD, 58)
    lines = wrap(draw, "Simple trackers for calories, training, and groceries", title, 680)
    y = 180
    for line in lines:
        draw.text((490, y), line, font=title, fill=INK)
        y += 72
    sub = font(SANS, 28)
    draw.text((490, y + 20), "Guides and templates for personal logs.", font=sub, fill=GREEN)
    path = IMAGE_DIR / "social-card.png"
    img.save(path, "PNG", optimize=True)
    return path


def build_icons():
    mark = monogram(512)
    mark.save(IMAGE_DIR / "logo-mark.png", "PNG", optimize=True)
    mark.resize((180, 180), Image.Resampling.LANCZOS).save(
        ROOT / "assets" / "apple-touch-icon.png", "PNG", optimize=True
    )
    mark.resize((32, 32), Image.Resampling.LANCZOS).save(
        ROOT / "assets" / "favicon-32.png", "PNG", optimize=True
    )
    sizes = [mark.resize((s, s), Image.Resampling.LANCZOS) for s in (16, 32, 48)]
    sizes[-1].save(
        ROOT / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48)],
        append_images=sizes[:-1],
    )


def main():
    PIN_DIR.mkdir(parents=True, exist_ok=True)
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    for spec in PINS:
        path = build_pin(spec)
        with Image.open(path) as check:
            if check.size != (1000, 1500):
                raise SystemExit(f"Unexpected size for {path.name}: {check.size}")
        print(path.relative_to(ROOT), path.stat().st_size)
    print(build_social().relative_to(ROOT))
    build_icons()
    print("icons ok")


if __name__ == "__main__":
    main()
