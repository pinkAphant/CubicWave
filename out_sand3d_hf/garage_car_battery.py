"""12V automotive lead-acid car battery with 6 red cell caps, terminal posts, and carry arch."""
import sand3d as s3d

CASE_BLACK = ("plastic", "#1E2024")
LID_DARK = ("plastic", "#26292E")
CAP_RED = ("glossy_plastic", "#C82E28")
LEAD_POST = ("brushed_steel", "#AEB6BE")
COLLAR_RED = ("plastic", "#D4302A")
COLLAR_BLUE = ("plastic", "#2458B8")

W, D, H = 280, 180, 220


def build():
    parts = []
    # Main ribbed matte-black battery case (268 x 168 x 174 at z=0)
    case = s3d.at(s3d.material(s3d.box("battery_case", 268, 168, 174), *CASE_BLACK), z=0)
    parts.append(case)

    # Side vertical reinforcing ribs
    for rx in (-96, -32, 32, 96):
        rib = s3d.at(s3d.material(s3d.box(f"case_rib_{rx}", 14, 176, 150), *CASE_BLACK), x=rx, y=0, z=12)
        parts.append(rib)

    # Overhanging molded top cover (280 x 180 x 26 at z=174..200)
    lid = s3d.at(s3d.material(s3d.box("battery_top_cover", 280, 180, 26), *LID_DARK), z=174)
    parts.append(lid)

    # 6 top cell vent cap plugs in red glossy_plastic (z=198..212)
    with s3d.facets(8):
        for idx, cx in enumerate((-90, -54, -18, 18, 54, 90)):
            cap = s3d.at(
                s3d.material(s3d.cylinder(f"cell_vent_cap_{idx+1}", 22, 14), *CAP_RED),
                x=cx, y=-32, z=198,
            )
            parts.append(cap)

        # Positive (+) and Negative (-) terminal posts + colored collar rings (z=198..220)
        for side, tx, col in (("pos", -96, COLLAR_RED), ("neg", 96, COLLAR_BLUE)):
            collar = s3d.at(
                s3d.material(s3d.cylinder(f"terminal_collar_{side}", 32, 14), *col),
                x=tx, y=48, z=194,
            )
            post = s3d.at(
                s3d.material(s3d.cylinder(f"terminal_post_{side}", 20, 22), *LEAD_POST),
                x=tx, y=48, z=198,
            )
            parts.extend([collar, post])

    # Raised side carry strap arch on top/back
    for side, sx in (("left", -128), ("right", 128)):
        post = s3d.at(s3d.material(s3d.box(f"carry_strap_post_{side}", 18, 22, 18), *LID_DARK), x=sx, y=0, z=198)
        parts.append(post)
    strap_bar = s3d.at(s3d.material(s3d.box("carry_strap_arch", 264, 14, 12), *LID_DARK), x=0, y=0, z=208)
    parts.append(strap_bar)

    return s3d.assembly("garage_car_battery", *parts)
