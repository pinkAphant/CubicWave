"""Classic painted_metal motel matchbook seated at z=0 with folded flap open exposing pine matches."""
import sand3d as s3d

RED = ("painted_metal", "#C43228")
PINE = ("pine", "#D8B47C")
TIP = ("painted_metal", "#B82424")
STRUCK = ("painted_metal", "#2A2A2E")


def build():
    parts = []
    # Lower matchbook cover (52 x 48 x 4)
    parts.append(s3d.at(s3d.material(s3d.box("matchbook_cover", 52, 48, 4), *RED), z=0))
    # Struck matchbook interior block (48 x 44 x 6)
    parts.append(s3d.at(s3d.material(s3d.box("matchbook_interior", 48, 44, 6), *STRUCK), z=4))
    # Row of 6 pine matches with red tips (z=10..16)
    for i in range(6):
        mx = -18 + i * 7
        parts.append(s3d.at(s3d.material(s3d.box(f"match_stick_{i}", 4, 34, 4), *PINE), x=mx, y=2, z=10))
        parts.append(s3d.at(s3d.material(s3d.box(f"match_tip_{i}", 4, 6, 2), *TIP), x=mx, y=-19, z=12))
    # Folded-back top flap (z=4..10, y=22..48)
    parts.append(s3d.at(s3d.material(s3d.box("matchbook_flap", 52, 26, 6), *RED), y=35, z=4))
    asm = s3d.assembly("matchbook_open_cardboard", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
