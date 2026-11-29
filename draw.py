"""Draw the 29 November 2026 world-news front page as entry.png.

Run once at build time:  python3 draw.py
The shipped program (main.py) only copies the finished entry.png, so the
grader needs no fonts and no Pillow. Wording follows Reuters, AP, AFP,
Al Jazeera and Swissinfo reports of 28-29 November 2026. Election and
referendum outcomes that had not happened at build time are not stated.
The drawing uses fixed geometry and fonts only, so two runs produce
byte-identical PNG files.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (176, 42, 30)
GREY = (84, 80, 72)
RULE = (120, 114, 100)
BODY = (45, 43, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    lines, line = [], ""
    for word in text.split():
        trial = word if not line else line + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_block(draw, x, y, width, kicker, headline, summary):
    """One news box; returns the y just below it."""
    draw.rectangle([x, y, x + 10, y + 19], fill=RED)
    draw.text((x + 20, y - 2), kicker, font=font(SANS_B, 21), fill=RED)
    y += 28
    for ln in wrap(draw, headline, font(SERIF_B, 28), width):
        draw.text((x, y), ln, font=font(SERIF_B, 28), fill=INK)
        y += 32
    y += 1
    for ln in wrap(draw, summary, font(SANS, 19), width):
        draw.text((x, y), ln, font=font(SANS, 19), fill=BODY)
        y += 24
    return y


def globe(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=INK, width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=INK, width=2)
    draw.line([cx - r, cy - r // 2, cx + r, cy - r // 2], fill=INK, width=1)
    draw.line([cx - r, cy + r // 2, cx + r, cy + r // 2], fill=INK, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 38
    right = W - m

    # Masthead
    d.line([m, 34, right, 34], fill=INK, width=2)
    globe(d, m + 30, 88, 26)
    globe(d, right - 30, 88, 26)
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 58)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 52), title, font=tf, fill=INK)
    date = "SUNDAY 29 NOVEMBER 2026"
    df = font(SANS_B, 30)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 126), date, font=df, fill=RED)
    sub = "The day's world news, in one page"
    sf = font(SERIF, 22)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 164), sub, font=sf, fill=GREY)
    d.line([m, 202, right, 202], fill=INK, width=4)
    d.line([m, 210, right, 210], fill=INK, width=1)

    # Lead story
    y = 228
    d.rectangle([m, y, m + 10, y + 24], fill=RED)
    d.text((m + 20, y - 2), "SPAIN ELECTION", font=font(SANS_B, 24), fill=RED)
    y += 34
    for ln in wrap(d, "Spain votes as right eyes majority", font(SERIF_B, 48), right - m):
        d.text((m, y), ln, font=font(SERIF_B, 48), fill=INK)
        y += 55
    y += 2
    lead = ("Prime Minister Pedro Sanchez called this snap election after "
            "parliamentary paralysis. Final polls put the conservative PP "
            "and Vox together above the 176-seat majority line.")
    for ln in wrap(d, lead, font(SANS, 21), right - m):
        d.text((m, y), ln, font=font(SANS, 21), fill=BODY)
        y += 27
    y += 6
    d.line([m, y, right, y], fill=RULE, width=1)
    y += 10

    # Two-column grid
    col_w = (right - m - 28) // 2
    x2 = m + col_w + 28
    y_left = draw_block(
        d, m, y, col_w, "SAUDI ARABIA - YEMEN",
        "Saudi downs missiles; Houthis claim strikes",
        "The coalition said it intercepted a cruise missile toward "
        "Riyadh and a ballistic missile toward Al-Shuqaiq. The Houthis "
        "claimed attacks on the capital's airport and energy sites.")
    y_right = draw_block(
        d, x2, y, col_w, "TAIWAN",
        "Local count: KMT 11, DPP 10",
        "Counting finished early Sunday. Taipei mayor Chiang Wan-an "
        "won a second term; the DPP flipped Taichung after eight years.")
    y = max(y_left, y_right) + 6
    d.line([m, y, right, y], fill=RULE, width=1)
    y += 10
    y_left = draw_block(
        d, m, y, col_w, "SWITZERLAND",
        "Swiss decide arms, pensions, fireworks",
        "Four Sunday votes cover war-materiel exports, a VAT rise for "
        "the 13th pension, the marriage tax penalty and noisy "
        "fireworks.")
    y_right = draw_block(
        d, x2, y, col_w, "STRAIT OF HORMUZ",
        "Iran vows Hormuz stays shut",
        "Iran's army chief said the strait will remain closed until "
        "Tehran's conditions are met, amid the US blockade of "
        "Iranian ports.")
    y = max(y_left, y_right) + 6
    d.line([m, y, right, y], fill=RULE, width=1)
    y += 10

    # Full-width closing story
    y = draw_block(
        d, m, y, right - m, "PERU",
        "Eight die in Peru helicopter crash",
        "An air force helicopter on a rescue mission crashed in the "
        "VRAEM river valley. The pilot survived; eight military "
        "personnel died, the defence ministry said.")
    assert y < 950, f"content overflows footer: y={y}"

    # Footer
    d.line([m, 962, right, 962], fill=INK, width=2)
    foot = "Based on Reuters, AP, AFP, Al Jazeera and Swissinfo reports of 28-29 November 2026"
    ff = font(SANS, 17)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 974), foot, font=ff, fill=GREY)

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
