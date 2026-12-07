"""bed_loft_twin_desk_bay — 1140x2060x1980 mm twin high-clearance loft bed with open
under-bed desk bay (clear 1000x1920x1460), 5-rung end ladder at -Y, 3-sided
tubular guardrails, sleeping platform top at z=1480, mattress top z=1670."""
import sand3d as s3d

W, D, H = 1140, 2060, 1980
STEEL = ("painted_metal", "#343A42")
FABRIC = ("fabric", "#EAE6DE")

POST = 50
DECK_TOP = 1480
MAT_W, MAT_D, MAT_H = 990, 1900, 190


def build():
    parts = []
    # four 50x50 corner posts, floor to 1980
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"corner_post_{'l' if sx < 0 else 'r'}{'f' if sy < 0 else 'b'}",
                        POST, POST, H),
                x=sx * (W / 2 - POST / 2), y=sy * (D / 2 - POST / 2), z=0), *STEEL))

    # upper sleeping platform deck z=1460..1480
    deck = s3d.at(s3d.box("platform_deck", W - 100, D - 100, 20), z=DECK_TOP - 20)
    parts.append(s3d.material(deck, *STEEL))
    # under-bed diagonal braces (desk bay stays open at center)
    with s3d.facets(8):
        for sy in (-1, 1):
            brace = s3d.wire(f"brace_{'f' if sy < 0 else 'b'}",
                             [(-(W / 2 - 60), sy * (D / 2 - 60), 120),
                              ((W / 2 - 60), sy * (D / 2 - 60), DECK_TOP - 15)], 30)
            parts.append(s3d.material(brace, *STEEL))

    # bare twin mattress z=1480..1670
    parts.append(s3d.material(s3d.chamfer(s3d.at(
        s3d.box("twin_mattress", MAT_W, MAT_D, MAT_H), z=DECK_TOP), 20), *FABRIC))

    # 3-sided tubular guardrails z=1660..1960 (skip -Y ladder end)
    rail_z0, rail_z1 = 1660, 1960
    gy = D / 2 - 75
    with s3d.facets(8):
        for z in (rail_z0, rail_z1):
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"guardrail_back_{z}", 32, W - 2 * POST),
                x=-(W / 2 - POST), y=gy, z=z, ry=90), *STEEL))
        for sx in (-1, 1):
            gx = sx * (W / 2 - 75)
            for z in (rail_z0, rail_z1):
                parts.append(s3d.material(s3d.at(
                    s3d.cylinder(f"guardrail_side_{sx}_{z}", 32, D - 60),
                    x=gx, y=(D - 60) / 2, z=z, rx=90), *STEEL))
        for sy in (-1, 1, 0):
            yy = gy if sy == 0 else sy * (D / 2 - 125)
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"stanchion_{sx}_{sy}", 32, rail_z1 - rail_z0),
                x=gx, y=yy, z=rail_z0), *STEEL))

    # 5-rung vertical ladder on -Y end frame
    rail_y = -(D / 2 - 25)
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"ladder_rail_{sx}", 40, 40, H),
            x=sx * 300, y=rail_y, z=0), *STEEL))
    with s3d.facets(8):
        for i in range(5):
            z = 300 + i * 340
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"ladder_rung_{i}", 30, 560),
                x=-280, y=rail_y, z=z, ry=90), *STEEL))
    return s3d.assembly("bed_loft_twin_desk_bay", *parts)
