import os
import struct
import zlib

SIZE = 1024

BG = (250, 243, 230)
CIRCLE_BG = (255, 233, 201)
BODY = (120, 180, 210)
HEAD = (160, 210, 230)
OUTLINE = (70, 110, 140)
SCREEN = (40, 55, 75)
EYE = (140, 240, 255)
CHEEK = (245, 160, 160)
ACCENT = (240, 180, 80)
BELLY = (210, 235, 245)
HEART = (240, 120, 130)
CUP = (255, 255, 255)
BROWN = (120, 80, 50)
SLEEVE = (200, 140, 90)
STEAM = (170, 170, 170)

canvas = bytearray(SIZE * SIZE * 3)


def set_px(x, y, color):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        i = (y * SIZE + x) * 3
        canvas[i:i + 3] = bytes(color)


def fill_rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(SIZE, y1)):
        base = y * SIZE * 3
        row = bytes(color) * (min(SIZE, x1) - max(0, x0))
        canvas[base + max(0, x0) * 3: base + min(SIZE, x1) * 3] = row


def fill_circle(cx, cy, r, color):
    for y in range(cy - r, cy + r + 1):
        dy = y - cy
        span = int((r * r - dy * dy) ** 0.5)
        fill_rect(cx - span, y, cx + span + 1, y + 1, color)


def rounded_rect(x0, y0, x1, y1, radius, color, outline=None, width=0):
    for y in range(y0, y1):
        for x in range(x0, x1):
            dx = max(x0 + radius - x, 0, x - (x1 - radius - 1))
            dy = max(y0 + radius - y, 0, y - (y1 - radius - 1))
            dist = (dx * dx + dy * dy) ** 0.5
            if dist <= radius:
                if outline is not None and dist > radius - width:
                    set_px(x, y, outline)
                elif outline is not None and (
                    x < x0 + width or x >= x1 - width or y < y0 + width or y >= y1 - width
                ):
                    set_px(x, y, outline)
                else:
                    set_px(x, y, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = width // 2
    for i in range(steps + 1):
        x = x0 + (x1 - x0) * i // steps
        y = y0 + (y1 - y0) * i // steps
        fill_circle(x, y, r, color)


def smile(cx, cy, r, color, width=9):
    for y in range(cy, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if r - width <= d <= r:
                set_px(x, y, color)


def steam_arc(cx, cy, r, color):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if r - 7 <= d <= r and x >= cx:
                set_px(x, y, color)


def sparkle(cx, cy, color):
    for dy in range(-26, 27):
        span = max(0, 8 - abs(dy) // 3)
        fill_rect(cx - span, cy + dy, cx + span + 1, cy + dy + 1, color)
    for dx in range(-26, 27):
        span = max(0, 8 - abs(dx) // 3)
        fill_rect(cx + dx, cy - span, cx + dx + 1, cy + span + 1, color)


def draw():
    fill_rect(0, 0, SIZE, SIZE, BG)
    fill_circle(512, 512, 400, CIRCLE_BG)
    # body and belly
    rounded_rect(312, 430, 712, 800, 90, BODY, OUTLINE, 10)
    rounded_rect(412, 560, 612, 740, 50, BELLY, OUTLINE, 6)
    fill_circle(512, 640, 30, HEART)
    # head and face
    rounded_rect(272, 190, 752, 470, 110, HEAD, OUTLINE, 10)
    rounded_rect(332, 250, 692, 420, 80, SCREEN)
    fill_circle(430, 330, 30, EYE)
    fill_circle(594, 330, 30, EYE)
    smile(512, 345, 42, EYE)
    fill_circle(385, 375, 25, CHEEK)
    fill_circle(639, 375, 25, CHEEK)
    # antenna and ears
    thick_line(512, 190, 512, 120, 12, OUTLINE)
    fill_circle(512, 110, 30, ACCENT)
    rounded_rect(232, 290, 282, 380, 20, ACCENT, OUTLINE, 6)
    rounded_rect(742, 290, 792, 380, 20, ACCENT, OUTLINE, 6)
    # arms
    thick_line(330, 560, 430, 650, 34, OUTLINE)
    thick_line(694, 560, 594, 650, 34, OUTLINE)
    # coffee cup
    rounded_rect(422, 610, 602, 780, 28, CUP, BROWN, 8)
    fill_rect(422, 655, 602, 705, SLEEVE)
    fill_circle(500, 675, 13, HEART)
    fill_circle(524, 675, 13, HEART)
    for y in range(680, 703):
        span = 24 - (y - 680)
        fill_rect(512 - span, y, 512 + span + 1, y + 1, HEART)
    rounded_rect(412, 584, 612, 622, 16, BROWN)
    steam_arc(485, 535, 30, STEAM)
    steam_arc(540, 535, 30, STEAM)
    # feet and sparkles
    rounded_rect(360, 800, 480, 850, 24, OUTLINE)
    rounded_rect(544, 800, 664, 850, 24, OUTLINE)
    for cx, cy in [(190, 240), (840, 210), (170, 620), (855, 640)]:
        sparkle(cx, cy, ACCENT)


def png_bytes():
    raw = bytearray()
    stride = SIZE * 3
    for y in range(SIZE):
        raw.append(0)
        raw.extend(canvas[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + chunk(b"IEND", b"")
    )


def main() -> None:
    draw()
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(png_bytes())


if __name__ == "__main__":
    main()
