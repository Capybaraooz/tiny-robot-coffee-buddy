import os

from PIL import Image, ImageDraw

SIZE = 1024


def draw_robot() -> Image.Image:
    img = Image.new("RGB", (SIZE, SIZE), (250, 243, 230))
    d = ImageDraw.Draw(img)

    # soft background circle
    d.ellipse([112, 112, 912, 912], fill=(255, 233, 201))

    # body
    d.rounded_rectangle([312, 430, 712, 800], radius=90, fill=(120, 180, 210), outline=(70, 110, 140), width=10)
    # belly panel
    d.rounded_rectangle([412, 560, 612, 740], radius=50, fill=(210, 235, 245), outline=(70, 110, 140), width=6)
    # heart light on belly
    d.ellipse([482, 610, 542, 670], fill=(240, 120, 130))

    # head
    d.rounded_rectangle([272, 190, 752, 470], radius=110, fill=(160, 210, 230), outline=(70, 110, 140), width=10)
    # face screen
    d.rounded_rectangle([332, 250, 692, 420], radius=80, fill=(40, 55, 75))
    # eyes
    d.ellipse([400, 300, 460, 360], fill=(140, 240, 255))
    d.ellipse([564, 300, 624, 360], fill=(140, 240, 255))
    # smile
    d.arc([462, 320, 562, 390], start=15, end=165, fill=(140, 240, 255), width=10)
    # cheeks
    d.ellipse([360, 360, 410, 390], fill=(245, 160, 160))
    d.ellipse([614, 360, 664, 390], fill=(245, 160, 160))

    # antenna
    d.line([512, 190, 512, 120], fill=(70, 110, 140), width=12)
    d.ellipse([482, 80, 542, 140], fill=(240, 180, 80), outline=(70, 110, 140), width=6)

    # ears
    d.rounded_rectangle([232, 290, 282, 380], radius=20, fill=(240, 180, 80), outline=(70, 110, 140), width=6)
    d.rounded_rectangle([742, 290, 792, 380], radius=20, fill=(240, 180, 80), outline=(70, 110, 140), width=6)

    # arms holding the cup
    d.line([330, 560, 430, 650], fill=(70, 110, 140), width=34)
    d.line([694, 560, 594, 650], fill=(70, 110, 140), width=34)

    # coffee cup
    d.rounded_rectangle([422, 610, 602, 780], radius=28, fill=(255, 255, 255), outline=(120, 80, 50), width=8)
    d.rectangle([422, 655, 602, 705], fill=(200, 140, 90))
    # heart on the sleeve
    d.ellipse([487, 662, 512, 687], fill=(240, 120, 130))
    d.ellipse([512, 662, 537, 687], fill=(240, 120, 130))
    d.polygon([(488, 680), (536, 680), (512, 702)], fill=(240, 120, 130))
    # lid
    d.rounded_rectangle([412, 584, 612, 622], radius=16, fill=(120, 80, 50))
    # steam
    d.arc([465, 505, 505, 565], start=270, end=90, fill=(170, 170, 170), width=8)
    d.arc([520, 505, 560, 565], start=270, end=90, fill=(170, 170, 170), width=8)

    # sparkles
    for cx, cy in [(190, 240), (840, 210), (170, 620), (855, 640)]:
        d.polygon(
            [(cx, cy - 26), (cx + 8, cy - 8), (cx + 26, cy), (cx + 8, cy + 8),
             (cx, cy + 26), (cx - 8, cy + 8), (cx - 26, cy), (cx - 8, cy - 8)],
            fill=(240, 180, 80),
        )

    # feet
    d.rounded_rectangle([360, 800, 480, 850], radius=24, fill=(70, 110, 140))
    d.rounded_rectangle([544, 800, 664, 850], radius=24, fill=(70, 110, 140))

    return img


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    draw_robot().save(out_path, format="PNG")


if __name__ == "__main__":
    main()
