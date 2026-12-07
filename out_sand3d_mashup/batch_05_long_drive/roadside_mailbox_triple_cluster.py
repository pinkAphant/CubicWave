"""Rural roadside cluster of 3 mismatched mailboxes mounted on a weathered timber T-bar (1120x520x1280 mm)."""
import sand3d as s3d

PINE = ("pine", "#8C6E4B")
BOX_A = ("painted_metal", "#2E4A68")
BOX_B = ("painted_metal", "#8C3B28")
BOX_C = ("brushed_steel", "#8C9298")
RED = ("painted_metal", "#C43228")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("post", 115, 115, 1050), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 1080, 120, 65), *PINE), z=1010))
    for sx, mat in ((-360, BOX_A), (0, BOX_B), (360, BOX_C)):
        parts.append(s3d.at(s3d.material(s3d.box(f"mb_{sx}", 205, 490, 120), *mat), x=sx, z=1075))
        with s3d.facets(14):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arch_{sx}", 205, 490), *mat), x=sx, y=245, z=1185, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box(f"flag_{sx}", 10, 16, 110), *RED), x=sx + 108, y=-130, z=1140))
    asm = s3d.assembly("roadside_mailbox_triple_cluster", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
