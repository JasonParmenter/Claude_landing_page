from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets"


NAVY = (44, 64, 84)
NAVY_DARK = (31, 46, 61)
RED = (223, 63, 59)
SURFACE = (244, 245, 247)
INK = (31, 34, 42)
MUTED = (102, 112, 131)
WHITE = (255, 255, 255)
LINE = (221, 226, 232)


FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REGULAR, size)


def open_asset(name):
    return Image.open(OUT / name).convert("RGBA")


def add_shadow(base, box, radius=28, blur=34, offset=(0, 18), opacity=72):
    x1, y1, x2, y2 = box
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(shadow)
    shifted = (x1 + offset[0], y1 + offset[1], x2 + offset[0], y2 + offset[1])
    draw.rounded_rectangle(shifted, radius=radius, fill=(0, 0, 0, opacity))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(shadow)


def rounded_image(img, radius):
    mask = Image.new("L", img.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, img.width, img.height), radius=radius, fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.alpha_composite(img)
    out.putalpha(mask)
    return out


def fit_image(img, size, position=(0.5, 0.0)):
    return ImageOps.fit(img, size, method=Image.Resampling.LANCZOS, centering=position)


def paste_screen(base, img, box, radius=10, position=(0.5, 0.0)):
    x1, y1, x2, y2 = box
    fitted = fit_image(img, (x2 - x1, y2 - y1), position=position)
    base.alpha_composite(rounded_image(fitted, radius), (x1, y1))


def dashboard_monitor():
    dashboard = open_asset("fuel-home-dashboard.png")
    detail = open_asset("tank-detail-view.png")

    base = Image.new("RGBA", (1600, 1000), SURFACE + (255,))
    draw = ImageDraw.Draw(base)

    add_shadow(base, (126, 102, 1354, 792), radius=26, blur=34, opacity=62)
    draw.rounded_rectangle((126, 102, 1354, 792), radius=26, fill=(18, 26, 36))
    draw.rounded_rectangle((154, 130, 1326, 764), radius=14, fill=WHITE)
    paste_screen(base, dashboard, (154, 130, 1326, 764), radius=12, position=(0.5, 0.0))
    draw.rounded_rectangle((126, 102, 1354, 792), radius=26, outline=(14, 22, 31), width=5)
    draw.ellipse((723, 112, 735, 124), fill=(47, 56, 68))

    draw.polygon(
        [(58, 792), (1422, 792), (1518, 890), (0, 890)],
        fill=(209, 215, 223),
    )
    draw.polygon(
        [(620, 812), (860, 812), (930, 858), (550, 858)],
        fill=(181, 190, 202),
    )
    draw.rounded_rectangle((42, 878, 1476, 906), radius=14, fill=(235, 238, 242))

    add_shadow(base, (835, 342, 1488, 796), radius=18, blur=28, opacity=62)
    draw.rounded_rectangle((835, 342, 1488, 796), radius=18, fill=WHITE, outline=LINE, width=2)
    paste_screen(base, detail, (858, 366, 1465, 772), radius=12, position=(0.52, 0.12))

    base.convert("RGB").save(OUT / "mockup-dashboard-computer.png", quality=95)


def reporting_laptop():
    history = open_asset("tank-level-history.png")
    compliance = open_asset("compliance-dashboard.png")

    base = Image.new("RGBA", (1600, 1000), (245, 247, 250, 255))
    draw = ImageDraw.Draw(base)

    add_shadow(base, (126, 102, 1354, 792), radius=26, blur=34, opacity=62)
    draw.rounded_rectangle((126, 102, 1354, 792), radius=26, fill=(18, 26, 36))
    draw.rounded_rectangle((154, 130, 1326, 764), radius=14, fill=WHITE)
    paste_screen(base, compliance, (154, 130, 1326, 764), radius=12, position=(0.5, 0.0))
    draw.rounded_rectangle((126, 102, 1354, 792), radius=26, outline=(14, 22, 31), width=5)
    draw.ellipse((723, 112, 735, 124), fill=(47, 56, 68))

    draw.polygon(
        [(58, 792), (1422, 792), (1518, 890), (0, 890)],
        fill=(209, 215, 223),
    )
    draw.polygon(
        [(620, 812), (860, 812), (930, 858), (550, 858)],
        fill=(181, 190, 202),
    )
    draw.rounded_rectangle((42, 878, 1476, 906), radius=14, fill=(235, 238, 242))

    add_shadow(base, (822, 402, 1488, 782), radius=18, blur=28, opacity=62)
    draw.rounded_rectangle((822, 402, 1488, 782), radius=18, fill=WHITE, outline=LINE, width=2)
    paste_screen(base, history, (844, 424, 1466, 760), radius=12, position=(0.5, 0.0))

    base.convert("RGB").save(OUT / "mockup-reporting-computer.png", quality=95)


if __name__ == "__main__":
    dashboard_monitor()
    reporting_laptop()
