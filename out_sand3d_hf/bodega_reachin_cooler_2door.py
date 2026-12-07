"""bodega_reachin_cooler_2door — 1400x780x2060 mm twin-door reach-in beer/soda cooler."""
import sand3d as s3d

BLACK = ("painted_metal", "#23262A")
GLOW = ("light", "#EAF6FF")
WHITE = ("light", "#F2FAFF")
CHROME = ("chrome", "#CFD6DC")
ALUM = ("aluminium", "#C0C6CC")
GLASS = ("glass", "#DDF0F4")
STOCK = [("glossy_plastic", "#D6342C"), ("glossy_plastic", "#2E86AB"),
         ("glossy_plastic", "#F2C14E"), ("glossy_plastic", "#4E9A51"),
         ("glossy_plastic", "#F5F1E6")]


def build():
    parts = []
    cab = s3d.at(s3d.box("cooler_cabinet", 1400, 780, 2060), z=0)
    cavity = s3d.at(s3d.box("cooler_cavity_cut", 1260, 820, 1540), y=-20, z=280)
    cab = s3d.cut(cab, cavity)
    for i in range(5):
        louvre = s3d.at(s3d.box(f"grille_cut_{i}", 1100, 30, 16), y=-385, z=70 + i * 36)
        cab = s3d.cut(cab, louvre)
    parts.append(s3d.material(cab, *BLACK))

    # backlit header marquee recessed into the top front
    parts.append(s3d.material(
        s3d.at(s3d.box("header_marquee", 1360, 60, 190), y=-350, z=1810), *WHITE))
    # glowing rear interior wall
    parts.append(s3d.material(
        s3d.at(s3d.box("lit_interior_wall", 1264, 20, 1544), y=310, z=278), *GLOW))

    # 5 chrome wire shelves stocked with bottles and cans
    for i in range(5):
        zc = 400 + i * 285
        parts.append(s3d.material(
            s3d.at(s3d.box(f"wire_shelf_{i}", 1264, 560, 12), y=-20, z=zc), *CHROME))
        for j in range(8):
            x = -520 + j * 150
            kind, col = STOCK[(i + j) % len(STOCK)]
            if j % 2:
                with s3d.facets(8):
                    parts.append(s3d.material(
                        s3d.at(s3d.cylinder(f"bottle_{i}_{j}", 90, 240), x=x, y=100, z=zc + 12), kind, col))
            else:
                with s3d.facets(8):
                    parts.append(s3d.material(
                        s3d.at(s3d.cylinder(f"can_{i}_{j}", 80, 150), x=x, y=100, z=zc + 12), kind, col))

    # twin framed glass doors on opposite jambs
    for x, tag, jaxis, jname, hinge_sx in (
            (-315, "l", "-Z", "cooler_door_l", -1),
            (315, "r", "Z", "cooler_door_r", 1)):
        dw = 620
        st_in = s3d.at(s3d.box(f"door_stile_in_{tag}", 46, 50, 1500),
                       x=x + (dw / 2 - 23 if hinge_sx < 0 else -dw / 2 + 23), y=-360, z=300)
        st_out = s3d.at(s3d.box(f"door_stile_out_{tag}", 46, 50, 1500),
                        x=x - (dw / 2 - 23 if hinge_sx < 0 else -dw / 2 + 23), y=-360, z=300)
        ra_t = s3d.at(s3d.box(f"door_rail_top_{tag}", dw - 92, 50, 46), x=x, y=-360, z=1754)
        ra_b = s3d.at(s3d.box(f"door_rail_bot_{tag}", dw - 92, 50, 46), x=x, y=-360, z=300)
        pane = s3d.at(s3d.box(f"door_pane_{tag}", dw - 184, 16, 1408), x=x, y=-360, z=346)
        hx = x - hinge_sx * (dw / 2 - 60)
        handle = s3d.at(s3d.cylinder(f"door_handle_{tag}", 30, 850), x=hx, y=-375, z=560)
        with s3d.facets(8):
            frames = [s3d.material(p, *ALUM) for p in (st_in, st_out, ra_t, ra_b)]
            handle = s3d.material(handle, *CHROME)
        pane = s3d.material(pane, *GLASS, opacity=0.28)
        leaf = s3d.group(f"door_leaf_{tag}", *frames, pane, handle)
        s3d.joint(jname, leaf, on=s3d.bbox(cab, f"{'-' if hinge_sx < 0 else '+'}X-Y-Z"),
                  kind="revolute", axis=jaxis, range=(0, 105))
        parts.append(leaf)

    return s3d.assembly("bodega_reachin_cooler_2door", *parts)
