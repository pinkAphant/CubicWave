"""Tabletop printmaking etching roller press with star wheel."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
CHROME = ("chrome", "#DCE2E8")
ALU = ("aluminium", "#C8D0D8")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Base plate (440 x 340 x 24 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("press_base_plate", 440, 340, 24), *STEEL), z=0))

    # Side frames (200 x 32 x 220 at z=24)
    parts.append(s3d.at(s3d.material(s3d.box("press_side_frame_l", 200, 32, 220), *STEEL), x=-110, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("press_side_frame_r", 200, 32, 220), *STEEL), x=110, z=24))

    # Lower & upper chrome rollers (d=64, len=200, rx=90)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("press_lower_roller", 64, 200), *CHROME), x=-100, y=-40, z=100, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("press_upper_roller", 64, 200), *CHROME), x=-100, y=40, z=180, ry=90))

    # Flat aluminium press bed (200 x 240 x 16 at z=132)
    parts.append(s3d.at(s3d.material(s3d.box("press_bed", 200, 240, 16), *ALU), z=132))

    # 4-spoke star wheel on +X side (d=140, total X=440)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("star_wheel_hub", 36, 24), *STEEL), x=200, y=0, z=180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("star_wheel_rim", 140, 16), *RUBBER), x=204, y=0, z=180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("star_spoke_1", 12, 140, 16), *STEEL), x=206, y=0, z=172))
        parts.append(s3d.at(s3d.material(s3d.box("star_spoke_2", 12, 16, 140), *STEEL), x=206, y=0, z=110))

    return s3d.assembly("hobby_etching_press_tabletop", *parts)
