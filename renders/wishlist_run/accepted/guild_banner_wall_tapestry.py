"""Wall-mounted emerald guild tapestry on oak rod 980x140x1680 mm."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
EMERALD = ("fabric", "#285848")
BRASS = ("brass", "#E2B44C")


def build():
    parts = []
    # Oak mounting rod at z=1620..1680 (top of bounding box)
    with s3d.facets(8):
        rod = s3d.at(s3d.material(s3d.cylinder("oak_rod", 44, 980), *OAK), x=-490, y=0, z=1620, ry=90)
        parts.append(rod)
        for sx in (-1, 1):
            finial = s3d.at(s3d.material(s3d.sphere(f"brass_finial_{sx}", 56), *BRASS), x=sx * 462, y=0, z=1614)
            parts.append(finial)

    # Woven emerald tapestry cloth (920 x 24 x 1420) at z=180..1600
    cloth = s3d.at(s3d.material(s3d.box("tapestry_cloth", 920, 24, 1420), *EMERALD), x=0, y=0, z=180)
    parts.append(cloth)

    # Brass trim border strips (front & back)
    for sy in (-1, 1):
        trim_top = s3d.at(s3d.material(s3d.box(f"brass_trim_top_{sy}", 920, 12, 36), *BRASS), x=0, y=sy * 16, z=1564)
        trim_bot = s3d.at(s3d.material(s3d.box(f"brass_trim_bot_{sy}", 920, 12, 36), *BRASS), x=0, y=sy * 16, z=180)
        parts.extend([trim_top, trim_bot])

    # Central brass emblem medallion
    with s3d.facets(8):
        emblem = s3d.at(s3d.material(s3d.cylinder("brass_emblem", 220, 20), *BRASS), x=0, y=-12, z=890, rx=90)
        parts.append(emblem)

    return s3d.assembly("guild_banner_wall_tapestry", *parts)
