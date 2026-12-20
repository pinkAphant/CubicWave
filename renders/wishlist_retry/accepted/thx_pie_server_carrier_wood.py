"""Vented wooden double-tier pie carrier box with hinged lid."""
import sand3d as s3d

OAK = ("oak", "#A47647")
BRASS = ("brass", "#C99B45")
PIE = ("oak", "#C68B59")


def build():
    parts = []
    # Lower oak carrier base (310 x 310 x 140)
    base_floor = s3d.at(s3d.material(s3d.box("carrier_base_floor", 310, 310, 16), *OAK), z=0)
    parts.append(base_floor)

    # Lattice-sided oak walls (z=16..140)
    for name, w, d, x, y in [
        ("wall_front", 310, 16, 0, -147),
        ("wall_back", 310, 16, 0, 147),
        ("wall_left", 16, 278, -147, 0),
        ("wall_right", 16, 278, 147, 0),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, w, d, 124), *OAK), x=x, y=y, z=16))

    # Interior pie shelf + two pies
    shelf = s3d.at(s3d.material(s3d.box("interior_pie_shelf", 278, 278, 12), *OAK), z=74)
    parts.append(shelf)
    with s3d.facets(8):
        for i, px in enumerate([-65, 65]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pie_lower_{i}", 110, 36), *PIE), x=px, y=0, z=16))

    # Hinged top lid (z=140..165)
    lid_panel = s3d.at(s3d.material(s3d.box("carrier_lid_panel", 310, 310, 16), *OAK), z=140)
    lid_handle = s3d.at(s3d.material(s3d.box("lid_swing_handle", 140, 16, 12), *BRASS), y=0, z=153)
    lid_group = s3d.group("carrier_lid_group", lid_panel, lid_handle)
    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(base_floor, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_group)

    # Brass latch on front
    latch = s3d.at(s3d.material(s3d.box("brass_front_latch", 36, 12, 36), *BRASS), y=-155, z=110)
    parts.append(latch)

    return s3d.assembly("thx_pie_server_carrier_wood", *parts)
