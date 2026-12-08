"""Vintage hand-crank spirit mimeograph duplicator (460x520x380 mm)."""
import sand3d as s3d

BLUE = ("painted_metal", "#5C7888")
STEEL = ("brushed_steel", "#9EA4AA")
OAK = ("oak", "#7A5836")


def build():
    parts = []
    # Steel side frames cradling the central ink drum
    for sx in (-190, 190):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_frame_{sx}", 24, 320, 220), *BLUE), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 404, 320, 24), *BLUE), z=0))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ink_drum", 150, 340), *STEEL), x=-170, z=150, ry=90))
    # Angled paper feed tray
    parts.append(s3d.at(s3d.material(s3d.box("paper_tray", 340, 200, 16), *BLUE), y=-180, z=120, rx=-20))
    # Oak crank handle on the right frame
    parts.append(s3d.at(s3d.material(s3d.box("crank_arm", 16, 16, 110), *OAK), x=214, y=0, z=110))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_grip", 30, 60), *OAK), x=200, y=0, z=220, ry=90))
    return s3d.assembly("retro_mimeograph_duplicator", *parts)
