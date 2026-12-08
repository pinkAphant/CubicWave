"""station_propane_tank_cage — 1180x780x1620 mm outdoor propane cylinder exchange cage.

Welded mesh cabinet (steel #464a50) with a hinged front gate carrying a handle,
a blue header sign (painted_metal #2e5896) and six 20-lb tanks (painted_metal
#eae6dc) seated on the floor.
"""
import sand3d as s3d

STEEL = ("steel", "#464A50")
BLUE = ("painted_metal", "#2E5896")
TANK = ("painted_metal", "#EAE6DC")

W, D, H = 1180, 780, 1620


def build():
    parts = []
    # welded mesh cabinet: floor, back, two sides, top
    parts.append(s3d.material(s3d.box("cage_floor", W, D, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("cage_back", W, 40, H - 40), *STEEL), z=40, y=D / 2 - 20))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_side_{sx}", 40, D - 40, H - 40), *STEEL),
                            x=sx * (W / 2 - 20), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("cage_top", W, D, 40), *STEEL), z=H - 40))

    # hinged front gate with handle
    gate = s3d.at(s3d.material(s3d.box("gate_panel", W - 80, 30, H - 80), *STEEL), y=-(D / 2 - 15), z=40)
    handle = s3d.at(s3d.material(s3d.box("gate_handle", 30, 60, 160), *STEEL),
                     x=W / 2 - 120, y=-(D / 2 - 30), z=800)
    gate = s3d.group("gate_hinge", gate, handle)
    s3d.joint("gate_hinge", gate, on=s3d.bbox(parts[2], "-X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    parts.append(gate)

    # header sign
    parts.append(s3d.at(s3d.material(s3d.box("header_sign", W - 80, 60, 220), *BLUE),
                        y=-(D / 2 - 30), z=H - 260))

    # six 20-lb tanks: two rows of three
    with s3d.facets(12):
        for i in range(6):
            tx = -380 + (i % 3) * 380
            ty = -120 if i < 3 else 120
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"propane_tank_{i}", 240, 560), *TANK),
                                x=tx, y=ty, z=40))
    return s3d.assembly("station_propane_tank_cage", *parts)
