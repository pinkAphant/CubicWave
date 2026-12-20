"""Single Gothic garden gate with faceted bat-wing medallion."""
import sand3d as s3d

ROCK = ("rock", "#4A4E52")
MOSS = ("moss", "#3A5A34")
IRON = ("steel", "#23262B")


def build():
    parts = []
    for side, px in [("left", -585), ("right", 585)]:
        pier = s3d.at(s3d.material(s3d.box(f"stone_pier_{side}", 180, 180, 1910), *ROCK), x=px, z=0)
        cap = s3d.at(s3d.material(s3d.box(f"moss_cap_{side}", 180, 180, 40), *MOSS), x=px, z=1910)
        parts.extend([pier, cap])

    # Iron gate leaf (990 mm wide)
    leaf_parts = []
    for bx in (-420, -210, 0, 210, 420):
        leaf_parts.append(s3d.at(s3d.material(s3d.box(f"bar_{bx}", 24, 24, 1740), *IRON), x=bx, z=40))
    for rz in (60, 1680):
        leaf_parts.append(s3d.at(s3d.material(s3d.box(f"rail_{rz}", 990, 28, 40), *IRON), x=0, z=rz))

    with s3d.facets(8):
        medallion = s3d.at(s3d.material(s3d.cylinder("bat_medallion", 220, 36), *IRON), x=0, z=860, rx=90)
        leaf_parts.append(medallion)
        for wx in (-160, 160):
            wing = s3d.at(s3d.material(s3d.cone(f"bat_wing_{wx}", 140, 180, d2=24), *IRON), x=wx, z=860, ry=90 if wx > 0 else -90)
            leaf_parts.append(wing)

    for sx in (-300, -100, 100, 300):
        leaf_parts.append(s3d.at(s3d.material(s3d.cone(f"top_spike_{sx}", 24, 110, d2=4), *IRON), x=sx, z=1720))

    leaf = s3d.group("gate_leaf_group", *leaf_parts)
    s3d.joint("gate_leaf_hinge", leaf, on=s3d.bbox(parts[0], "+X-Z"), axis="Z", range=(0, 95))

    return s3d.assembly("sd_haunted_gate_bat_medallion_single", *parts, leaf)
