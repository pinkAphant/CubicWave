"""bed_queen_walnut_midcentury — 1620x2140x1020 mm mid-century queen walnut
platform bed with tapered legs and paneled headboard at +Y."""
import sand3d as s3d

W, D, H = 1620, 2140, 1020
WALNUT = ("walnut", "#5C3A21")
FABRIC = ("fabric", "#ECE8E0")

LEG_D, LEG_H = 52, 210


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(s3d.cone(f"tapered_leg_{sx}_{sy}", LEG_D + 14, LEG_H, d2=LEG_D),
                             x=sx * (W / 2 - 90), y=sy * (D / 2 - 90), z=0)
                parts.append(s3d.material(leg, *WALNUT))

    # bevel-edged walnut bed frame z=206..326
    parts.append(s3d.material(s3d.chamfer(s3d.at(
        s3d.box("bed_frame", W, D, 120), z=206), 12), *WALNUT))

    # gently paneled walnut headboard 1620x60x690 at +Y, z=330..1020
    parts.append(s3d.material(s3d.at(
        s3d.box("headboard", W, 60, 690), y=D / 2 - 30, z=330), *WALNUT))
    for px in (-520, 0, 520):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"hb_panel_{px}", 460, 10, 570), x=px, y=D / 2 - 63, z=390), *WALNUT))

    # bare chamfered queen mattress z=310..560
    parts.append(s3d.material(s3d.chamfer(s3d.at(
        s3d.box("queen_mattress", 1520, 2030, 250), z=310), 25), *FABRIC))
    return s3d.assembly("bed_queen_walnut_midcentury", *parts)
