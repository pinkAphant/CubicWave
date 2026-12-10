"""Vice City C12 club_malibu neon palm sign seated at z=0: midnight navy and hot pink freestanding roadside neon palm-tree sign on pedestal base.

Uses s3d.facets(8) for curved solids and keeps all parts grounded cleanly at z=0.
"""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2440")
PINK = ("plastic", "#FF4D8D")
CYAN = ("plastic", "#38E8FF")
CONCRETE = ("concrete", "#D8D4C8")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    with s3d.facets(8):
        # Heavy concrete pedestal base seated at z=0
        base = s3d.at(s3d.material(s3d.box("sign_pedestal_base", 400, 400, 120), *CONCRETE), z=0)
        parts.append(base)

        # Midnight navy central trunk column rising to z=2100
        trunk = s3d.at(s3d.material(s3d.box("sign_trunk_column", 140, 140, 1980), *NAVY), z=120)
        parts.append(trunk)

        # Hot pink neon palm crown fronds radiating at top (z=2100)
        for i, (fx, fy, rz) in enumerate(((-180, 0, 25), (180, 0, -25), (0, -180, 90), (0, 180, 90))):
            frond = s3d.at(s3d.material(s3d.box(f"neon_frond_{i}", 220, 60, 40), *PINK), x=fx, y=fy, z=2060, rz=rz)
            parts.append(frond)

        # Glowing cyan neon marquee plaque mounted on trunk
        plaque = s3d.at(s3d.material(s3d.box("neon_marquee_plaque", 320, 40, 260), *CYAN), y=-90, z=1560)
        parts.append(plaque)

    return s3d.assembly("vice_malibu_neon_palm_sign", *parts)
