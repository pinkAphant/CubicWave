"""Vented wooden double-tier pie carrier box with hinged lid."""
import sand3d as s3d

OAK = ("oak", "#A47647")
BRASS = ("brass", "#C99B45")
PIE_A = ("ceramic", "#D8A86A")
PIE_B = ("ceramic", "#B86A3C")


def build():
    parts = []
    # Lower oak carrier base (310 x 310 x 148)
    base_outer = s3d.at(s3d.material(s3d.box("carrier_base", 310, 310, 148), *OAK), z=0)
    base_cav = s3d.at(s3d.box("carrier_cav", 274, 274, 124), z=16)
    base = s3d.cut(base_outer, base_cav)
    parts.append(base)

    # Interior pie shelves & pies
    with s3d.facets(8):
        for i, (sz, mat) in enumerate([(52, PIE_A), (96, PIE_B)]):
            shelf = s3d.at(s3d.material(s3d.box(f"pie_shelf_{i}", 274, 274, 10), *OAK), z=sz)
            pie = s3d.at(s3d.material(s3d.cylinder(f"pie_{i}", 220, 28), *mat), z=sz + 10)
            parts.extend([shelf, pie])

    # Hinged upper lid (z = 148..165)
    lid_outer = s3d.at(s3d.material(s3d.box("carrier_lid", 310, 310, 17), *OAK), z=148)
    lid_cav = s3d.at(s3d.box("lid_cav", 274, 274, 10), z=148)
    lid = s3d.cut(lid_outer, lid_cav)
    parts.append(s3d.at(lid, z=148))

    # Brass latch & swing handle
    latch = s3d.at(s3d.material(s3d.box("brass_latch", 44, 14, 36), *BRASS), y=-155, z=118)
    handle = s3d.at(s3d.material(s3d.box("swing_handle", 160, 16, 16), *BRASS), y=0, z=149)
    parts.extend([latch, handle])

    lid_grp = s3d.group("lid_hinge_group", lid, handle)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_grp)

    return s3d.assembly("thx_pie_server_carrier_wood", *parts)
