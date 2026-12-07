"""Metric 1500x1080x1350 mm open-top cast concrete terraced rectangular basement egress window well seated at z=0 (open +Y side and open top, no cover): 140 mm thick U-shaped retaining walls, two integral 380 mm tall stepped escape ledges along the inner back wall, recessed steel floor drain grate, and chamfered top coping."""
import sand3d as s3d

W, D, H = 1500, 1080, 1350
WT, FLOOR = 140, 100

CONCRETE = ("concrete", "#8d8e8a")
STEEL = ("steel", "#4f555c")


def build():
    floor = s3d.material(s3d.box("well_floor", W, D, FLOOR), *CONCRETE)
    # steel drain grate seated on the floor with a recessed bar grid
    grate = s3d.material(s3d.at(s3d.box("drain_grate", 240, 240, 16), y=180, z=FLOOR), *STEEL)
    grate = s3d.cut(grate, *[s3d.at(s3d.box("grate_slot", 200, 24, 20),
                                      y=180 - 72 + i * 48, z=FLOOR + 4)
                             for i in range(4)])

    # U-shaped retaining walls, open on +Y and on top (inset 4 mm from the coping)
    back = s3d.material(s3d.at(s3d.box("well_back_wall", W, WT, H - FLOOR - 40),
                                 y=-466, z=FLOOR), *CONCRETE)
    sides = [s3d.material(s3d.at(s3d.box("well_side_wall", WT, 936, H - FLOOR - 40),
                                  x=sx * (W / 2 - WT / 2 - 4), y=72, z=FLOOR),
                          *CONCRETE) for sx in (-1, 1)]

    # integral stepped escape ledges against the inner back wall (face y=-396)
    step1 = s3d.material(s3d.at(s3d.box("escape_ledge_low", 760, 400, 380),
                                  y=-196, z=FLOOR), *CONCRETE)
    step2 = s3d.material(s3d.at(s3d.box("escape_ledge_high", 760, 220, 380),
                                  y=-286, z=FLOOR + 380), *CONCRETE)

    # chamfered coping caps overhanging the wall tops by 4 mm
    caps = []
    for name, w, d, x, y in (("coping_back", 1332, 148, 0, -466),
                             ("coping_l", 148, 924, -(W / 2 - WT / 2 - 4), 76),
                             ("coping_r", 148, 924, W / 2 - WT / 2 - 4, 76)):
        cap = s3d.chamfer(s3d.at(s3d.box(name, w, d, 40), x=x, y=y, z=H - 40), 14)
        caps.append(s3d.material(cap, *CONCRETE))
    return s3d.assembly("egress_well_concrete_1500", floor, grate, back,
                        *sides, step1, step2, *caps)
