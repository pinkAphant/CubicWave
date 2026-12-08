"""Stylized low-poly circus tent entrance arch with twin striped columns and marquee bulbs."""
import sand3d as s3d

RED = ("painted_metal", "#E03828")
GOLD = ("painted_metal", "#E8B820")
CREAM = ("painted_metal", "#F4EAD8")
BULB = ("light", "#FFE45E")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    with s3d.facets(12):
        for side, cx in [("left", -1200), ("right", 1200)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arch_base_{side}", 420, 120), *STEEL), x=cx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arch_col_{side}", 260, 2200), *RED), x=cx, z=120))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arch_band_{side}", 280, 220), *CREAM), x=cx, z=1100))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arch_cap_{side}", 340, 100), *GOLD), x=cx, z=2320))

    # Arched midway banner bridge spanning 3000 mm wide
    parts.append(s3d.at(s3d.material(s3d.box("arch_bridge_deck", 2680, 240, 160), *GOLD), z=2420))
    parts.append(s3d.at(s3d.material(s3d.box("arch_bridge_crown", 2400, 200, 220), *RED), z=2580))
    parts.append(s3d.at(s3d.material(s3d.box("arch_bridge_sign", 1400, 220, 200), *CREAM), z=2600))

    # Marquee bulbs along the bridge
    with s3d.facets(6):
        for bx in (-1000, -500, 0, 500, 1000):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"marquee_bulb_{bx}", 90), *BULB), x=bx, y=-130, z=2500))

    return s3d.assembly("ev_circus_tent_rig_circus_entrance_arch", *parts)
