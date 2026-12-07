"""bodega_propane_tank_cage — 1120x840x1780 mm steel-mesh propane exchange cage."""
import sand3d as s3d

BLUE = ("painted_metal", "#264B7A")
WHITE = ("painted_metal", "#EDEFE8")
BRASS = ("brass", "#C9A24B")
STEEL = ("steel", "#5A6168")


def build():
    parts = []
    # base slab + roof hood
    base = s3d.at(s3d.box("cage_base", 1120, 840, 20), z=0)
    parts.append(s3d.material(base, *BLUE))
    roof = s3d.at(s3d.box("cage_roof", 1120, 840, 40), z=1740)
    parts.append(s3d.material(roof, *BLUE))
    # corner posts
    posts = {}
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(s3d.box(f"cage_post_{sx}_{sy}", 40, 40, 1740), x=sx * 540, y=sy * 380, z=20)
            parts.append(s3d.material(post, *BLUE))
            posts[(sx, sy)] = post
    # rear + side security bars (low-poly)
    with s3d.facets(8):
        for i in range(8):
            x = -440 + i * 125
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"bar_back_{i}", 14, 1720), x=x, y=380, z=20), *BLUE))
        for sy, tag in ((-1, "l"), (1, "r")):
            for i in range(5):
                y = -300 + i * 150
                parts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"bar_side_{tag}_{i}", 14, 1720), x=sy * 540, y=y, z=20), *BLUE))

    # central shelf
    parts.append(s3d.material(
        s3d.at(s3d.box("cage_shelf", 1040, 720, 30), y=0, z=820), *STEEL))

    # 6 white LPG cylinders: 3 below the shelf, 3 above
    with s3d.facets(12):
        for row, zc in enumerate((20, 850)):
            for i, x in enumerate((-330, 0, 330)):
                idx = row * 3 + i
                parts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"lpg_tank_{idx}", 310, 460), x=x, y=-100, z=zc), *WHITE))
                with s3d.facets(8):
                    parts.append(s3d.material(
                        s3d.at(s3d.cylinder(f"lpg_valve_{idx}", 70, 70), x=x, y=-100, z=zc + 460), *BRASS))

    # barred front door with padlock hasp, hinged on the right jamb post
    with s3d.facets(8):
        door_parts = []
        st_l = s3d.at(s3d.box("door_frame_l", 40, 40, 1720), x=-500, y=-380, z=20)
        st_r = s3d.at(s3d.box("door_frame_r", 40, 40, 1720), x=500, y=-380, z=20)
        ra_t = s3d.at(s3d.box("door_rail_top", 960, 40, 40), y=-380, z=20)
        ra_b = s3d.at(s3d.box("door_rail_bot", 960, 40, 40), y=-380, z=1700)
        for p in (st_l, st_r, ra_t, ra_b):
            door_parts.append(s3d.material(p, *BLUE))
        for i in range(7):
            x = -396 + i * 132
            door_parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"door_bar_{i}", 14, 1640), x=x, y=-380, z=60), *BLUE))
        hasp = s3d.at(s3d.box("padlock_hasp", 60, 24, 110), x=470, y=-384, z=810)
        door_parts.append(s3d.material(hasp, *STEEL))
        leaf = s3d.group("cage_door_leaf", *door_parts)
        s3d.joint("cage_door", leaf, on=s3d.bbox(posts[(1, -1)], "-Y-Z"),
                  kind="revolute", axis="-Z", range=(0, 110))
        parts.append(leaf)

    return s3d.assembly("bodega_propane_tank_cage", *parts)
