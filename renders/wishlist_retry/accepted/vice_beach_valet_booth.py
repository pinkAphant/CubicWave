"""Powder-blue and sandy-beige octagonal beach valet booth with wrap-around glass."""
import sand3d as s3d

POWDER_BLUE = ("painted_metal", "#8EC5E8")
SAND_BEIGE = ("painted_metal", "#E0CBB0")
GLASS = ("glass", "#8AC4E8")
LIGHT = ("light", "#FFE45E")
STEEL = ("brushed_steel", "#CFD6DC")

WIDTH = 1200
DEPTH = 1200
HEIGHT = 2200


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("octagonal_base", 1040, 140), *SAND_BEIGE), z=0)
        parts.append(base)

    # 8-facet octagonal lower skirt & upper cornice
    skirt = s3d.at(s3d.material(s3d.cylinder("oct_skirt", 1000, 320), *POWDER_BLUE), z=140)
    cornice = s3d.at(s3d.material(s3d.cylinder("oct_cornice", 1080, 140), *SAND_BEIGE), z=1760)
    parts.extend([skirt, cornice])

    # 8 vertical corner posts
    for i in range(8):
        import math
        ang = math.radians(i * 45)
        px = int(round(460 * math.cos(ang)))
        py = int(round(460 * math.sin(ang)))
        post = s3d.at(
            s3d.material(s3d.box(f"oct_post_{i}", 72, 72, 1320), *POWDER_BLUE),
            x=px,
            y=py,
            z=440,
        )
        parts.append(post)

    # 8 wrap-around glass window panels
    for i in range(8):
        import math
        ang = math.radians(i * 45 + 22.5)
        gx = int(round(420 * math.cos(ang)))
        gy = int(round(420 * math.sin(ang)))
        pane = s3d.at(
            s3d.material(s3d.box(f"oct_glass_{i}", 340, 16, 1280), *GLASS),
            x=gx,
            y=gy,
            z=460,
            rz=i * 45 + 22.5,
        )
        parts.append(pane)

    # Overhanging octagonal roof canopy + glowing yellow valet beacon
    with s3d.facets(8):
        roof = s3d.at(s3d.material(s3d.cylinder("oct_roof", WIDTH, 160), *POWDER_BLUE), z=1900)
        roof_trim = s3d.at(s3d.material(s3d.cylinder("oct_roof_trim", WIDTH - 40, 40), *SAND_BEIGE), z=2060)
        beacon = s3d.at(s3d.material(s3d.cylinder("valet_beacon", 220, 100), *LIGHT), z=2100)
        parts.extend([roof, roof_trim, beacon])

    return s3d.assembly("vice_beach_valet_booth", *parts)
