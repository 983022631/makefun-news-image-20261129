"""Build-time renderer for the 29 November 2026 front page.

Executing this file writes entry.png beside it. The contest program
never imports Pillow: it ships the finished PNG and copies it, so the
sandbox needs no fonts. Every headline below is tied to a wire report
dated 28 or 29 November 2026, and no vote outcome is asserted for a
ballot that was still open when this page was composed.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 38
INK = (20, 20, 20)
ACCENT = (176, 42, 30)
FAINT = (84, 80, 72)
HAIRLINE = (120, 114, 100)
TEXT = (45, 43, 40)
BACKGROUND = (247, 243, 232)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

LEAD = {
    "tag": "SPAIN ELECTION",
    "title": "Spain votes as right eyes majority",
    "body": (
        "Prime Minister Pedro Sanchez called this snap election after "
        "parliamentary paralysis. Final polls put the conservative PP "
        "and Vox together above the 176-seat majority line."
    ),
}

PAIRS = [
    (
        {
            "tag": "SAUDI ARABIA - YEMEN",
            "title": "Saudi downs missiles; Houthis claim strikes",
            "body": (
                "The coalition said it intercepted a cruise missile toward "
                "Riyadh and a ballistic missile toward Al-Shuqaiq. The "
                "Houthis claimed attacks on the capital's airport and "
                "energy sites."
            ),
        },
        {
            "tag": "TAIWAN",
            "title": "Local count: KMT 11, DPP 10",
            "body": (
                "Counting finished early Sunday. Taipei mayor Chiang "
                "Wan-an won a second term; the DPP flipped Taichung "
                "after eight years."
            ),
        },
    ),
    (
        {
            "tag": "SWITZERLAND",
            "title": "Swiss decide arms, pensions, fireworks",
            "body": (
                "Four Sunday votes cover war-materiel exports, a VAT "
                "rise for the 13th pension, the marriage tax penalty "
                "and noisy fireworks."
            ),
        },
        {
            "tag": "STRAIT OF HORMUZ",
            "title": "Iran vows Hormuz stays shut",
            "body": (
                "Iran's army chief said the strait will remain closed "
                "until Tehran's conditions are met, amid the US "
                "blockade of Iranian ports."
            ),
        },
    ),
]

CLOSER = {
    "tag": "PERU",
    "title": "Eight die in Peru helicopter crash",
    "body": (
        "An air force helicopter on a rescue mission crashed in the "
        "VRAEM river valley. The pilot survived; eight military "
        "personnel died, the defence ministry said."
    ),
}


def face(path, points):
    return ImageFont.truetype(path, points)


def lines_for(canvas, wording, style, limit):
    wrapped = []
    current = ""
    for token in wording.split():
        candidate = token if current == "" else current + " " + token
        if canvas.textlength(candidate, font=style) <= limit:
            current = candidate
        else:
            wrapped.append(current)
            current = token
    if current != "":
        wrapped.append(current)
    return wrapped


def paint_lines(canvas, wording, style, left, top, limit, leading, colour):
    cursor = top
    for chunk in lines_for(canvas, wording, style, limit):
        canvas.text((left, cursor), chunk, font=style, fill=colour)
        cursor += leading
    return cursor


def story_box(canvas, story, left, top, limit):
    canvas.rectangle([left, top, left + 10, top + 19], fill=ACCENT)
    canvas.text((left + 20, top - 2), story["tag"], font=face(SANS_BOLD, 21), fill=ACCENT)
    after_tag = top + 28
    after_title = paint_lines(canvas, story["title"], face(SERIF_BOLD, 28), left, after_tag, limit, 32, INK)
    return paint_lines(canvas, story["body"], face(SANS_REGULAR, 19), left, after_title + 1, limit, 24, TEXT)


def centred(canvas, wording, style, top, colour):
    span = canvas.textlength(wording, font=style)
    canvas.text(((PAGE - span) / 2, top), wording, font=style, fill=colour)


def small_globe(canvas, centre_x, centre_y, radius):
    canvas.ellipse([centre_x - radius, centre_y - radius, centre_x + radius, centre_y + radius], outline=INK, width=3)
    half = radius // 2
    canvas.ellipse([centre_x - half, centre_y - radius, centre_x + half, centre_y + radius], outline=INK, width=2)
    canvas.line([centre_x - radius, centre_y, centre_x + radius, centre_y], fill=INK, width=2)
    canvas.line([centre_x - radius, centre_y - half, centre_x + radius, centre_y - half], fill=INK, width=1)
    canvas.line([centre_x - radius, centre_y + half, centre_x + radius, centre_y + half], fill=INK, width=1)


def separator(canvas, top, right_edge):
    canvas.line([MARGIN, top, right_edge, top], fill=HAIRLINE, width=1)
    return top + 10


def render():
    sheet = Image.new("RGB", (PAGE, PAGE), BACKGROUND)
    pen = ImageDraw.Draw(sheet)
    right_edge = PAGE - MARGIN
    inner = right_edge - MARGIN

    pen.line([MARGIN, 34, right_edge, 34], fill=INK, width=2)
    small_globe(pen, MARGIN + 30, 88, 26)
    small_globe(pen, right_edge - 30, 88, 26)
    centred(pen, "THE WORLD TODAY", face(SERIF_BOLD, 58), 52, INK)
    centred(pen, "SUNDAY 29 NOVEMBER 2026", face(SANS_BOLD, 30), 126, ACCENT)
    centred(pen, "The day's world news, in one page", face(SERIF_REGULAR, 22), 164, FAINT)
    pen.line([MARGIN, 202, right_edge, 202], fill=INK, width=4)
    pen.line([MARGIN, 210, right_edge, 210], fill=INK, width=1)

    cursor = 228
    pen.rectangle([MARGIN, cursor, MARGIN + 10, cursor + 24], fill=ACCENT)
    pen.text((MARGIN + 20, cursor - 2), LEAD["tag"], font=face(SANS_BOLD, 24), fill=ACCENT)
    cursor = paint_lines(pen, LEAD["title"], face(SERIF_BOLD, 48), MARGIN, cursor + 34, inner, 55, INK)
    cursor = paint_lines(pen, LEAD["body"], face(SANS_REGULAR, 21), MARGIN, cursor + 2, inner, 27, TEXT)
    cursor = separator(pen, cursor + 6, right_edge)

    column = (inner - 28) // 2
    second = MARGIN + column + 28
    for left_story, right_story in PAIRS:
        left_end = story_box(pen, left_story, MARGIN, cursor, column)
        right_end = story_box(pen, right_story, second, cursor, column)
        cursor = separator(pen, max(left_end, right_end) + 6, right_edge)

    cursor = story_box(pen, CLOSER, MARGIN, cursor, inner)
    if cursor >= 950:
        raise ValueError("front page content reaches the footer")

    pen.line([MARGIN, 962, right_edge, 962], fill=INK, width=2)
    credit = "Based on Reuters, AP, AFP, Al Jazeera and Swissinfo reports of 28-29 November 2026"
    centred(pen, credit, face(SANS_REGULAR, 17), 974, FAINT)
    sheet.save("entry.png", format="PNG")
    print("wrote entry.png", sheet.size)


if __name__ == "__main__":
    render()
