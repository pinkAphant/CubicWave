"""C12 3 m commercial brushed_steel kitchen exhaust range hood with 5 baffle filters."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#C0C8D0")
ALUM = ("aluminium", "#AEB6BE")
LIGHT = ("light", "#FFF4D4")

W, D, H = 3000, 1200, 680


def build():
    parts = []
    # Tapered trapezoidal capture canopy (3000 x 1200 at z=0, 2860 x 1020 at z=520)
    bot_sec = s3d.at(s3d.rect(3000, 1200), z=0)
    top_sec = s3d.at(s3d.rect(2860, 1020), z=520)
    canopy_raw = s3d.loft("range_hood_canopy", bot_sec, top_sec)
    canopy_raw = s3d.at(s3d.material(canopy_raw, *BRUSHED), z=0)

    plenum_cut = s3d.at(s3d.box("plenum_recess_cavity", 2880, 1080, 440), x=0, y=0, z=0)
    canopy = s3d.cut(canopy_raw, plenum_cut)
    parts.append(canopy)

    # Top rectangular exhaust duct collar (z=516..680)
    duct = s3d.at(s3d.material(s3d.box("exhaust_duct_collar", 920, 480, 164), *BRUSHED), x=0, y=180, z=516)
    parts.append(duct)

    # 5 angled ribbed aluminium grease-baffle filter panels anchored into plenum ceiling (z=440)
    for f_i in range(5):
        fx = -1100 + f_i * 550
        baffle = s3d.at(
            s3d.material(s3d.box(f"grease_baffle_panel_{f_i+1}", 490, 32, 420), *ALUM),
            x=fx, y=310, z=130, rx=34,
        )
        parts.append(baffle)

    # Two recessed glowing warm-white vapor-proof light globes
    with s3d.facets(10):
        for side, gx in (("left", -760), ("right", 760)):
            globe = s3d.at(
                s3d.material(s3d.cylinder(f"vapor_light_globe_{side}", 180, 44), *LIGHT),
                x=gx, y=-220, z=410,
            )
            parts.append(globe)

    return s3d.assembly("diner_range_hood_3m", *parts)
