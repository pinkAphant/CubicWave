"""Three-wheel folding pet stroller with mesh canopy (520x860x980mm)."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
RUBBER = ("rubber", "#1E2024")
FABRIC = ("fabric", "#2A68C8")
HOOD = ("fabric", "#32363E")


def build():
    parts = []
    with s3d.facets(8):
        for i, wx in enumerate((-240, 240)):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"wheel_{i}", 220, 40), *RUBBER), x=wx - 20, z=110, ry=90)
            parts.append(wheel)
        rear = s3d.at(s3d.material(s3d.cylinder("wheel_rear", 220, 40), *RUBBER), x=-20, y=310, z=110, ry=90)
        parts.append(rear)

    # Tubular steel chassis rails
    for i, rx in enumerate((-220, 220)):
        rail = s3d.at(s3d.material(s3d.box(f"chassis_rail_{i}", 24, 760, 24), *STEEL), x=rx, y=0, z=220)
        parts.append(rail)
    cross = s3d.at(s3d.material(s3d.box("chassis_cross", 464, 24, 24), *STEEL), y=100, z=220)
    parts.append(cross)

    # Push handle
    for i, hx in enumerate((-220, 220)):
        upright = s3d.at(s3d.material(s3d.box(f"handle_upright_{i}", 24, 24, 740), *STEEL), x=hx, y=360, z=240)
        parts.append(upright)
    handle = s3d.at(s3d.material(s3d.box("push_handle", 464, 28, 28), *STEEL), y=360, z=952)
    parts.append(handle)

    # Fabric cabin tub
    tub_floor = s3d.at(s3d.material(s3d.box("cabin_floor", 420, 560, 40), *FABRIC), y=-20, z=244)
    tub_wall_l = s3d.at(s3d.material(s3d.box("cabin_wall_l", 30, 560, 260), *FABRIC), x=-200, y=-20, z=284)
    tub_wall_r = s3d.at(s3d.material(s3d.box("cabin_wall_r", 30, 560, 260), *FABRIC), x=200, y=-20, z=284)
    tub_wall_f = s3d.at(s3d.material(s3d.box("cabin_wall_f", 420, 30, 260), *FABRIC), y=-290, z=284)
    tub_wall_b = s3d.at(s3d.material(s3d.box("cabin_wall_b", 420, 30, 260), *FABRIC), y=250, z=284)
    parts.extend([tub_floor, tub_wall_l, tub_wall_r, tub_wall_f, tub_wall_b])

    # Mesh dome hood (hollowed box)
    hood_outer = s3d.at(s3d.box("hood_outer", 420, 340, 420), y=80, z=544)
    hood_cut = s3d.at(s3d.box("hood_cut", 360, 280, 380), y=80, z=524)
    hood = s3d.material(s3d.cut(hood_outer, hood_cut), *HOOD)
    parts.append(hood)

    return s3d.assembly("pet_dog_stroller_3wheel", *parts)
