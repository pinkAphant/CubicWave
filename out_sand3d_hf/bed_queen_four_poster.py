"""bed_queen_four_poster — 1640x2160x2060 mm queen four-poster canopy bed,
headboard at +Y, bare mattress, perimeter canopy rails at the post tops."""
import sand3d as s3d

W, D, H = 1640, 2160, 2060
WALNUT = ("walnut", "#4E311E")
FABRIC = ("fabric", "#ECE8DF")

POST = 70


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"poster_post_{sx}_{sy}", POST, POST, H),
                x=sx * (W / 2 - POST / 2), y=sy * (D / 2 - POST / 2), z=0), *WALNUT))

    # canopy perimeter rails z=1990..2060 (60 wide, embedded 5mm into posts)
    for sy in (-1, 1):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"canopy_rail_y_{sy}", W - 20, 50, 54),
            y=sy * (D / 2 - POST / 2), z=1992), *WALNUT))
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"canopy_rail_x_{sx}", 60, D - 100, 66),
            x=sx * (W / 2 - POST / 2), z=1986), *WALNUT))

    # side apron rails z=220..360
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"apron_rail_{sx}", 40, D - 2 * POST - 20, 140),
            x=sx * (W / 2 - POST - 20), z=220), *WALNUT))
    # foot rail
    parts.append(s3d.material(s3d.at(
        s3d.box("apron_rail_foot", W - 2 * POST - 20, 40, 140),
        y=-(D / 2 - POST - 20), z=224), *WALNUT))

    # mattress support platform z=300..320 (seats the bare mattress)
    parts.append(s3d.material(s3d.at(
        s3d.box("mattress_platform", 1520, 2030, 20), z=300), *WALNUT))

    # carved-panel headboard 1500x55x740 at +Y, z=360..1100 (back 4mm off post plane)
    hb_y = D / 2 - 55 / 2 - 4
    hb = s3d.at(s3d.box("headboard_panel", 1500, 55, 740), y=hb_y, z=360)
    for px in (-450, 0, 450):
        hb = s3d.cut(hb, s3d.at(s3d.box(f"hb_carve_{px}", 340, 70, 560), x=px, y=hb_y, z=470))
    parts.append(s3d.material(hb, *WALNUT))
    for px in (-450, 0, 450):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"hb_panel_insert_{px}", 320, 16, 540), x=px, y=hb_y - 37.5, z=480), *WALNUT))

    # bare chamfered queen mattress z=320..570
    parts.append(s3d.material(s3d.chamfer(s3d.at(
        s3d.box("queen_mattress", 1520, 2030, 250), z=320), 25), *FABRIC))
    return s3d.assembly("bed_queen_four_poster", *parts)
