"""Wheeled steel mesh utility cart loaded with track equipment."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#C8D0D8")
ORANGE = ("painted_metal", "#E06A28")
BLUE = ("painted_metal", "#2A68A8")
YELLOW = ("painted_metal", "#E8C238")


def build():
    parts = []
    # 4 caster wheels at z=0..120 (ry=90 centers Z at z_arg)
    with s3d.facets(8):
        for wx in (-720, 720):
            for wy in (-340, 340):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 120, 60), *RUBBER), x=wx - 30, y=wy, z=60, ry=90))

    # Lower steel tray frame at z=120..200
    parts.append(s3d.at(s3d.material(s3d.box("cart_lower_tray", 1650, 880, 80), *STEEL), z=120))
    # 4 corner posts at z=200..1280
    for px in (-795, 795):
        for py in (-410, 410):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 60, 60, 1080), *STEEL), x=px, y=py, z=200))
    # Upper tray at z=1280..1350
    parts.append(s3d.at(s3d.material(s3d.box("cart_upper_tray", 1650, 880, 70), *STEEL), z=1280))

    # Track equipment inside cart (z=200..1280)
    with s3d.facets(8):
        for i, jx in enumerate((-520, -320, -120, 80, 280)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"javelin_{i}", 24, 1060), *ORANGE), x=jx, y=-220, z=220))
        for i, (sx, sy) in enumerate(((-400, 180), (-240, 220), (-320, 60), (420, -160), (540, -80))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"shotput_{i}", 110), *CHROME), x=sx, y=sy, z=200))
        for i, bx in enumerate((220, 460)):
            parts.append(s3d.at(s3d.material(s3d.box(f"block_{i}", 180, 260, 140), *(BLUE if i == 0 else YELLOW)), x=bx, y=160, z=200))

    return s3d.assembly("ev_bleacher_sideline_track_equip_cart", *parts)
