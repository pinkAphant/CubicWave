"""Vice City C12 ocean_pink neon palm sign seated at z=0."""
import sand3d as s3d

PINK = ("painted_metal", "#F294B0")
WHITE = ("painted_metal", "#F4F4F6")
NEON = ("light", "#FF52A8")
CONCRETE = ("concrete", "#D8D4CC")
STEEL = ("steel", "#3A3F45")


def build():
    parts = []
    # Heavy concrete pedestal base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 400, 400, 220), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_collar", 220, 220, 80), *STEEL), z=220))
    # Pastel pink and white stucco signboard
    parts.append(s3d.at(s3d.material(s3d.box("sign_board", 400, 120, 1800), *PINK), z=300))
    parts.append(s3d.at(s3d.material(s3d.box("sign_face", 340, 140, 1700), *WHITE), z=350))
    # Vertical neon palm trunk + glowing frond bars
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_trunk", 48, 1100), *NEON), x=-60, y=-80, z=420))
    for fz in (1420, 1560, 1700):
        parts.append(s3d.at(s3d.material(s3d.box(f"frond_l_{fz}", 140, 30, 36), *NEON), x=-120, y=-80, z=fz))
        parts.append(s3d.at(s3d.material(s3d.box(f"frond_r_{fz}", 140, 30, 36), *NEON), x=120, y=-80, z=fz))
    return s3d.assembly("vice_pink_neon_palm_sign", *parts)
