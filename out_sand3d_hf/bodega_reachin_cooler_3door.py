"""bodega_reachin_cooler_3door — 2100x800x2100 mm triple-door beverage merchandiser."""
import sand3d as s3d

WHITE = ("painted_metal", "#ECEFE8")
ALUM = ("aluminium", "#BDC4CA")
GLOW = ("light", "#EEF8FF")
GLASS = ("glass", "#DCF0F4")
STEEL = ("brushed_steel", "#B8BFC6")
CHROME = ("chrome", "#D0D6DC")
STOCK = [("glossy_plastic", "#D6342C"), ("glossy_plastic", "#2E86AB"),
         ("glossy_plastic", "#F2C14E"), ("glossy_plastic", "#4E9A51"),
         ("glossy_plastic", "#F5F1E6"), ("glossy_plastic", "#8E44AD")]


def build():
    parts = []
    # cabinet with front-open interior cavity
    cab = s3d.at(s3d.box("cooler_cabinet", 2100, 800, 2100), z=0)
    cavity = s3d.at(s3d.box("cooler_cavity_cut", 2000, 830, 1680), y=-15, z=300)
    for i in range(4):
        slot = s3d.at(s3d.box(f"kick_vent_cut_{i}", 1600, 30, 18), y=-395, z=60 + i * 55)
        cab = s3d.cut(cab, slot) if i == 0 else s3d.cut(cab, slot)
    cab = s3d.cut(cab, cavity)
    parts.append(s3d.material(cab, *WHITE))

    # glowing back wall panel overlapping the cavity cut faces
    parts.append(s3d.material(
        s3d.at(s3d.box("lit_back_wall", 2004, 20, 1684), y=380, z=300), *GLOW))
    # proud header sign on the front
    parts.append(s3d.material(
        s3d.at(s3d.box("header_sign", 2060, 60, 160), y=-360, z=1936), *GLOW))

    # 5 stocked shelf tiers
    for i in range(5):
        zc = 430 + i * 290
        parts.append(s3d.material(
            s3d.at(s3d.box(f"shelf_{i}", 2004, 640, 14), y=-10, z=zc), *STEEL))
        for j in range(10):
            x = -900 + j * 200
            kind, col = STOCK[(i * 3 + j) % len(STOCK)]
            parts.append(s3d.material(
                s3d.at(s3d.box(f"stock_{i}_{j}", 130, 130, 200), x=x, y=100, z=zc + 14), kind, col))

    # two slim center mullions
    for x in (-350, 350):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"mullion_{x}", 40, 60, 1688), x=x, y=-366, z=296), *ALUM))

    # three framed glass doors, hinged at their side jambs
    for x, tag, jaxis, jname, hinge_sx in (
            (-660, "l", "-Z", "cooler_door_l", -1), (0, "c", "-Z", "cooler_door_c", -1),
            (660, "r", "Z", "cooler_door_r", 1)):
        dw = 640
        st_l = s3d.at(s3d.box(f"door_stile_l_{tag}", 50, 50, 1600), x=x - dw / 2 + 25, y=-370, z=330)
        st_r = s3d.at(s3d.box(f"door_stile_r_{tag}", 50, 50, 1600), x=x + dw / 2 - 25, y=-370, z=330)
        ra_t = s3d.at(s3d.box(f"door_rail_top_{tag}", dw - 100, 50, 50), x=x, y=-370, z=1930)
        ra_b = s3d.at(s3d.box(f"door_rail_bot_{tag}", dw - 100, 50, 50), x=x, y=-370, z=330)
        pane = s3d.at(s3d.box(f"door_pane_{tag}", dw - 200, 16, 1500), x=x, y=-370, z=380)
        hx = x - hinge_sx * (dw / 2 - 55)
        handle = s3d.at(s3d.cylinder(f"door_handle_{tag}", 30, 900), x=hx, y=-385, z=550)
        with s3d.facets(8):
            frames = [s3d.material(p, *ALUM) for p in (st_l, st_r, ra_t, ra_b)]
            handle = s3d.material(handle, *CHROME)
        pane = s3d.material(pane, *GLASS, opacity=0.28)
        leaf = s3d.group(f"door_leaf_{tag}", *frames, pane, handle)
        s3d.joint(jname, leaf, on=s3d.bbox(cab, f"{'-' if hinge_sx < 0 else '+' }X-Y-Z"),
                  kind="revolute", axis=jaxis, range=(0, 100))
        parts.append(leaf)

    return s3d.assembly("bodega_reachin_cooler_3door", *parts)
