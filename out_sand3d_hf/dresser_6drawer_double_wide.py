"""Six-drawer wide double bedroom dresser with mid-century oak legs."""
import sand3d as s3d

OAK = ("oak", "#A37648")
WALNUT = ("walnut", "#553620")

WIDTH = 1520
DEPTH = 500
HEIGHT = 860


def build():
    parts = []
    # Four mid-century oak legs (50 x 50 x 130) at z=0..130
    for lx in (-700, 700):
        for ly in (-200, 200):
            leg = s3d.at(
                s3d.material(s3d.box(f"dresser_leg_{lx}_{ly}", 50, 50, 130), *OAK),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

    # Wide oak carcass (1520 x 470 x 730 at z=130..860) divided into 6 clear bays
    carc_outer = s3d.at(
        s3d.material(s3d.box("dresser_carcass", WIDTH, DEPTH - 30, HEIGHT - 130), *OAK),
        y=15,
        z=130,
    )
    cutters = []
    for col_x in (-374, 374):
        for row_z in (154, 390, 626):
            cutters.append(s3d.at(s3d.box(f"bay_cut_{col_x}_{row_z}", 710, 440, 210), x=col_x, y=-15, z=row_z))
    carcass = s3d.cut(carc_outer, *cutters)
    parts.append(carcass)

    # Six box drawers with recessed walnut bevel pulls (total Y=500 mm)
    for col_tag, col_x in [("l", -374), ("r", 374)]:
        for r_idx, row_z in enumerate([154, 390, 626], start=1):
            dname = f"drawer_{col_tag}{r_idx}"
            dr_box = s3d.at(
                s3d.material(s3d.box(f"dresser_{dname}_box", 696, 430, 190), *OAK),
                x=col_x,
                y=-10,
                z=row_z + 6,
            )
            dr_face = s3d.at(
                s3d.material(s3d.box(f"dresser_{dname}_face", 706, 20, 206), *OAK),
                x=col_x,
                y=-230,
                z=row_z + 2,
            )
            dr_pull = s3d.at(
                s3d.material(s3d.box(f"dresser_{dname}_pull", 160, 16, 22), *WALNUT),
                x=col_x,
                y=-242,
                z=row_z + 150,
            )
            grp = s3d.group(f"dresser_{dname}_grp", dr_box, dr_face, dr_pull)
            parts.append(s3d.joint(dname, grp, on=s3d.bbox(carcass, "-Y"), kind="prismatic", axis="-Y", range=(0, 340)))

    return s3d.assembly("dresser_6drawer_double_wide", *parts)
