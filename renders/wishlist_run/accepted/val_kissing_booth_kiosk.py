"""Wooden carnival Kissing Booth kiosk with awning seated at z=0."""
import sand3d as s3d

WIDTH = 1100
DEPTH = 760
HEIGHT = 2150

CREAM = ("painted_metal", "#FAF7F2")
RED = ("velvet", "#DC2626")
GOLD = ("brass", "#D4AF37")
CHOC = ("glossy_plastic", "#5C3A21")
GLASS = ("glass", "#DFF2F8")


def build():
    parts = []
    # Counter booth base seated at z=0
    booth_base = s3d.at(s3d.material(s3d.box("booth_counter_base", WIDTH, DEPTH, 920), *CREAM), z=0)
    counter_top = s3d.at(s3d.material(s3d.box("counter_top", WIDTH + 40, DEPTH + 40, 40), *GOLD), z=920)
    parts.extend([booth_base, counter_top])

    # Side posts with heart cutouts
    for side, sx in [("left", -480), ("right", 480)]:
        post = s3d.at(s3d.material(s3d.box(f"post_{side}", 80, 80, 1230), *CREAM), x=sx, y=240, z=920)
        parts.append(post)

    # Top header beam + scalloped velvet awning
    header = s3d.at(s3d.material(s3d.box("top_header", WIDTH, 120, 140), *CREAM), y=240, z=2010)
    awning = s3d.at(s3d.material(s3d.box("velvet_awning", WIDTH + 60, DEPTH + 80, 60), *RED), y=-20, z=1870)
    parts.extend([header, awning])

    # Hanging 'KISSES' banner
    banner = s3d.at(s3d.material(s3d.box("kisses_banner", 680, 24, 160), *RED), y=-320, z=1710)
    parts.append(banner)

    # Jar of foil chocolates on counter
    with s3d.facets(8):
        jar = s3d.at(s3d.material(s3d.cylinder("choc_jar", 160, 220), *GLASS), x=280, y=-100, z=960)
        chocolates = s3d.at(s3d.material(s3d.cylinder("foil_chocolates", 130, 140), *CHOC), x=280, y=-100, z=970)
        parts.extend([jar, chocolates])

    return s3d.assembly("val_kissing_booth_kiosk", *parts)
