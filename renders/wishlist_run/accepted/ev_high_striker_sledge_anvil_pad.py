"""Compact steel diamond-plate high striker with twin-guide rail mast, brass gong, and oak mallet."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
BRASS = ("brass", "#D6A84C")
OAK = ("oak", "#8A5E36")
DARK = ("steel", "#23272C")


def build():
    parts = []
    # Compact diamond-plate launch platform (950 x 1250 x 120 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("launch_platform", 950, 1250, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("platform_tread_1", 820, 1120, 20), *DARK), z=120))

    # Twin-guide rail mast (z=120..2900)
    with s3d.facets(8):
        for side, sx in [("left", -180), ("right", 180)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"guide_rail_{side}", 48, 2780), *STEEL), x=sx, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("top_crossbar", 460, 120, 80), *STEEL), z=2820))

    # Brass gong bell at top
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("brass_gong", 260, 220, d2=120), *BRASS), z=2600))

    # Leaning 2-handed oak mallet resting against platform
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_handle", 36, 680), *OAK), x=280, y=-220, z=140, ry=-22))
        parts.append(s3d.at(s3d.material(s3d.box("mallet_head", 180, 110, 110), *OAK), x=520, y=-220, z=740, ry=-22))

    return s3d.assembly("ev_high_striker_sledge_anvil_pad", *parts)
