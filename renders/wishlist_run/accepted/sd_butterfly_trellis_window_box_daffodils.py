"""Cottage spring flower window box with daffodils and hyacinths."""
import sand3d as s3d

PINE = ("pine", "#F2EEE8")
IRON = ("painted_metal", "#2A2E34")
SOIL = ("soil", "#4E3828")
DAFF = ("plastic", "#FFE048")
HYAC = ("plastic", "#F498B8")
LEAF = ("leaf", "#3A7A38")

WIDTH = 960
DEPTH = 260
HEIGHT = 380


def build():
    parts = []
    # Pine louvered planter trough (960 x 220 x 180 at z=0)
    bot = s3d.at(s3d.material(s3d.box("trough_bottom", WIDTH, DEPTH - 40, 24), *PINE), z=0)
    front = s3d.at(s3d.material(s3d.box("trough_front", WIDTH, 24, 156), *PINE), y=-(DEPTH // 2 - 12), z=24)
    back = s3d.at(s3d.material(s3d.box("trough_back", WIDTH, 24, 156), *PINE), y=(DEPTH // 2 - 12), z=24)
    left = s3d.at(s3d.material(s3d.box("trough_left", 24, DEPTH - 48, 156), *PINE), x=-(WIDTH // 2 - 12), z=24)
    right = s3d.at(s3d.material(s3d.box("trough_right", 24, DEPTH - 48, 156), *PINE), x=(WIDTH // 2 - 12), z=24)
    soil = s3d.at(s3d.material(s3d.box("soil_bed", WIDTH - 48, DEPTH - 48, 120), *SOIL), z=24)
    parts.extend([bot, front, back, left, right, soil])

    # Iron brackets
    for bx in (-380, 380):
        bracket = s3d.at(s3d.material(s3d.box(f"iron_bracket_{bx}", 24, 24, 180), *IRON), x=bx, y=DEPTH // 2 - 12, z=0)
        parts.append(bracket)

    # Daffodils (left) and hyacinths (right)
    with s3d.facets(6):
        for i, dx in enumerate((-320, -160, 0)):
            stem = s3d.at(s3d.material(s3d.cylinder(f"daff_stem_{i}", 14, 160), *LEAF), x=dx, y=0, z=144)
            bloom = s3d.at(s3d.material(s3d.cone(f"daff_bloom_{i}", 64, 76, d2=24), *DAFF), x=dx, y=0, z=304)
            parts.extend([stem, bloom])
        for i, hx in enumerate((120, 260, 400)):
            stem = s3d.at(s3d.material(s3d.cylinder(f"hyac_stem_{i}", 16, 140), *LEAF), x=hx, y=0, z=144)
            bud = s3d.at(s3d.material(s3d.sphere(f"hyac_bud_{i}", 76), *HYAC), x=hx, y=0, z=284)
            parts.extend([stem, bud])

    return s3d.assembly("sd_butterfly_trellis_window_box_daffodils", *parts)
