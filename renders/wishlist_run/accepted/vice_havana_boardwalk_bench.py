"""Vice City C12 little_havana boardwalk bench seated at z=0: sunflower yellow (#e8b838) and turquoise (#2ab7ca) palm-avenue boardwalk bench with curved armrests and trash bin. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 650, 850, 1600
YELLOW = ("painted_metal", "#E8B838")
TEAL = ("painted_metal", "#2AB7CA")
STEEL = ("brushed_steel", "#B8C2CC")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # twin end frames: floor skids, rear uprights, seat rails
    for sx in (-285, 285):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 40, D - 60, 40), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 40, 60, 820), *STEEL), x=sx, y=300, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_rail_{sx}", 40, 560, 40), *STEEL), x=sx, z=400))
        # curved armrest: vertical post + horizontal pad
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_post_{sx}", 36, 36, 220), *STEEL), x=sx, y=-180, z=440))
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_pad_{sx}", 44, 300, 36), *YELLOW), x=sx, y=-40, z=640))
    # seat slats
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_slat_{i}", W - 80, 110, 30), *YELLOW), y=-195 + i * 130, z=440))
    # backrest slats leaning on the uprights
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{i}", W - 80, 30, 110), *TEAL), y=270, z=560 + i * 130, rx=-8))
    # palm-avenue finial post rising behind the backrest
    parts.append(s3d.at(s3d.material(s3d.box("finial_post", 60, 60, H - 40), *TEAL), y=300, z=40))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 120), *YELLOW), y=300, z=H - 120))
    # side trash bin bolted to the right end frame
    parts.append(s3d.at(s3d.material(s3d.box("bin_bracket", 60, 200, 40), *STEEL), x=325, y=-100, z=300))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("trash_bin", 220, 520), *DARK), x=415, y=-100, z=40))
        parts.append(s3d.at(s3d.material(s3d.torus("bin_rim", 220, 24), *TEAL), x=415, y=-100, z=540))
    return s3d.assembly("vice_havana_boardwalk_bench", *parts)
