"""Triangular corner shower caddy with slotted drain base, hooks, and suction cups."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
PLASTIC = ("plastic", "#DCEEF5")


def build():
    parts = []
    # Triangular slotted drain base seated at z=0 (225 x 225 x 12)
    tri_base = s3d.extrude("caddy_drain_base", s3d.poly([(0, 0), (225, 0), (0, 225)]), 12)
    slot_1 = s3d.at(s3d.box("drain_slot_1", 12, 90, 16), x=45, y=45, z=-2)
    slot_2 = s3d.at(s3d.box("drain_slot_2", 90, 12, 16), x=45, y=45, z=-2)
    tri_base = s3d.cut(tri_base, slot_1, slot_2)
    parts.append(s3d.material(tri_base, *STEEL))

    # Twin plastic suction cups at z=0
    with s3d.facets(8):
        for i, (cx, cy) in enumerate([(185, 40), (40, 185)]):
            cup = s3d.at(s3d.cylinder(f"suction_cup_{i}", 44, 14), x=cx, y=cy, z=0)
            parts.append(s3d.material(cup, *PLASTIC))

    # Vertical corner posts (z=12..84)
    parts.append(s3d.material(s3d.at(s3d.box("post_corner", 14, 14, 72), x=0, y=0, z=12), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("post_x", 14, 14, 72), x=211, y=0, z=12), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("post_y", 14, 14, 72), x=0, y=211, z=12), *STEEL))

    # Top wire rails (z=72..84)
    parts.append(s3d.material(s3d.at(s3d.box("rail_x", 225, 12, 12), x=112, y=0, z=72), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("rail_y", 12, 225, 12), x=0, y=112, z=72), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("rail_hyp", 12, 318, 12), x=112, y=112, z=72, rz=45), *STEEL))

    # Two soap hooks on rail_x
    for i, hx in enumerate([70, 140]):
        hook = s3d.at(s3d.box(f"soap_hook_{i}", 10, 24, 10), x=hx, y=-12, z=62)
        parts.append(s3d.material(hook, *STEEL))

    return s3d.assembly("shower_caddy_corner_suction", *parts)
