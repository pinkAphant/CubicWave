"""skate_kinked_rail_table_3x3 — 3000 x 3000 x 850 THPS School Courtyard Picnic Table + Kinked Flatbar.

200 mm C12 concrete plaza slab furnished with two iconic THPS street combo obstacles:
1. A yellow/chrome flat-down-flat KINKED grind rail (y = -750, z rising from 580 to 850).
2. A heavy timber-and-steel schoolyard picnic table (y = +600, top at z = 820) with twin
   grindable bench planks and tabletop!
"""
import sand3d as s3d

W, D, H = 3000, 3000, 850
SLAB_H = 200

CONCRETE = ("concrete", "#d8d4c8")
WOOD = ("oak", "#9e6b3b")
STEEL = ("painted_metal", "#23282d")
YELLOW = ("painted_metal", "#f2b705")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "box",
    "no_collider": ["rail_foot_l", "rail_foot_m", "rail_foot_r"],
    "roles": {
        "plaza_slab": "skate_slab",
        "kinked_rail": "grind_rail",
        "picnic_top": "grind_ledge",
        "picnic_bench_f": "grind_ledge",
        "picnic_bench_b": "grind_ledge",
        "picnic_frame": "skate_funbox",
        "rail_foot_l": "trim",
        "rail_foot_m": "trim",
        "rail_foot_r": "trim",
    },
}


def _kink_rail_profile():
    # (z, x) profile extruded 56 mm wide in Y:
    # Flat high bar on left x in [-1300, -400] at z = 800..850,
    # diagonal kink x in [-400, +400] dropping to z = 560..610,
    # flat low bar on right x in [+400, +1300] at z = 560..610.
    return [
        (800, -1300),
        (850, -1300),
        (850, -400),
        (610, 400),
        (610, 1300),
        (560, 1300),
        (560, 400),
        (800, -400),
    ]


def build():
    slab = s3d.material(s3d.box("plaza_slab", W, D, SLAB_H), *CONCRETE)
    s3d.chamfer(slab, 16, "top side")
    slab = s3d.cut(
        slab,
        s3d.at(s3d.box("jx", W + 40, 28, 12), z=SLAB_H - 10),
        s3d.at(s3d.box("jy", 28, D + 40, 12), z=SLAB_H - 10),
    )

    # Kinked flat-down-flat rail at y = -750 (extrude in (z, x) then orient along X)
    # Wait: _kink_rail_profile() as (x, z) extruded along Y by 56 mm with rx=90!
    kink_xz = [
        (-1300, 800),
        ( -400, 800),
        (  400, 560),
        ( 1300, 560),
        ( 1300, 610),
        (  400, 610),
        ( -400, 850),
        (-1300, 850),
    ]
    bar = s3d.at(s3d.extrude("kinked_rail", s3d.poly(kink_xz), 56), rx=90, y=-750 + 28)
    post_l = s3d.at(s3d.box("kpost_l", 50, 50, 600), x=-1150, y=-750, z=SLAB_H)
    post_m = s3d.at(s3d.box("kpost_m", 50, 50, 600), x=-400, y=-750, z=SLAB_H)
    post_r = s3d.at(s3d.box("kpost_r", 50, 50, 360), x=1150, y=-750, z=SLAB_H)
    rail = s3d.join(bar, post_l, post_m, post_r)
    s3d.material(rail, *YELLOW)

    foot_l = s3d.material(s3d.at(s3d.box("rail_foot_l", 200, 180, 16), x=-1150, y=-750, z=SLAB_H), *STEEL)
    foot_m = s3d.material(s3d.at(s3d.box("rail_foot_m", 200, 180, 16), x=-400, y=-750, z=SLAB_H), *STEEL)
    foot_r = s3d.material(s3d.at(s3d.box("rail_foot_r", 200, 180, 16), x=1150, y=-750, z=SLAB_H), *STEEL)

    # THPS School Picnic Table at y = +600 (length 2100 along X, overall depth 1360)
    leg_l = s3d.at(s3d.box("picnic_frame", 80, 1280, 260), x=-750, y=600, z=SLAB_H)
    leg_r = s3d.at(s3d.box("leg_r", 80, 1280, 260), x=750, y=600, z=SLAB_H)
    ped_l = s3d.at(s3d.box("ped_l", 80, 620, 570), x=-750, y=600, z=SLAB_H)
    ped_r = s3d.at(s3d.box("ped_r", 80, 620, 570), x=750, y=600, z=SLAB_H)
    frame = s3d.join(leg_l, leg_r, ped_l, ped_r)
    s3d.material(frame, *STEEL)

    top = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("picnic_top", 2100, 740, 50), y=600, z=SLAB_H + 570), 8),
        *WOOD)
    bench_f = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("picnic_bench_f", 2100, 280, 44), y=600 - 540, z=SLAB_H + 260), 8),
        *WOOD)
    bench_b = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("picnic_bench_b", 2100, 280, 44), y=600 + 540, z=SLAB_H + 260), 8),
        *WOOD)

    return s3d.assembly("skate_kinked_rail_table_3x3", slab, rail, frame,
                        top, bench_f, bench_b, foot_l, foot_m, foot_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_kinked_rail_table_3x3.glb")
