"""sf_turret_double — 900 x 1200 x 540 mm symmetric twin-barrel double turret.

Chamfered octagonal mount: loft frustum (8-gon d 900 -> 780, z 0..120) and an
offset click ring (8-gon d 700, z 130..210, 10 mm gap). Armoured central yoke
(chamfered box 440 x 360 x 220, z 210..430) carries one 6-gon barrel on each
side (d 160, len 1200, y -600..600, centre z 320, x = +-250) with glowing
cyan 8-gon emitter tips (d 120, y 530..600) and rear breech blocks. Safety-
orange stripes on both yoke cheeks; chamfered cupola (280 x 280 x 110, z
430..540) tops out exactly at z 540.
"""
import sand3d as s3d

STEEL = ("steel", "#a8abb0")
HOUSING = ("painted_metal", "#5E666E")
DARK = ("painted_metal", "#2E3238")
BARREL = ("painted_metal", "#7A8288")
ORANGE = ("painted_metal", "#D85A2A")
CYAN = ("light", "#3FE3FF")


def build():
    parts = []

    # Chamfered octagonal mount frustum, z 0..120.
    base = s3d.at(s3d.loft("mount_base",
                           s3d.at(s3d.polygon(8, 900), z=0),
                           s3d.at(s3d.polygon(8, 780), z=120)), z=0)
    parts.append(s3d.material(base, *STEEL))

    # Offset click-clack ring, z 130..210.
    ring = s3d.at(s3d.extrude("click_ring", s3d.polygon(8, 700), 80), z=130)
    parts.append(s3d.material(ring, *DARK))

    # Armoured central yoke, z 210..430.
    yoke = s3d.at(s3d.chamfer(s3d.box("central_yoke", 440, 360, 220),
                              40, "top side"), z=210)
    parts.append(s3d.material(yoke, *HOUSING))

    # Twin 6-gon barrels, one on each side of the yoke.
    barrels = None
    for k, sx in enumerate((1, -1)):
        barrel = s3d.at(s3d.extrude(f"laser_barrel_{k}", s3d.polygon(6, 160), 1200),
                        ry=90, rz=90, x=250 * sx, y=-600, z=320)
        barrels = barrel if barrels is None else s3d.join(barrels, barrel)
    parts.append(s3d.material(barrels, *BARREL))

    # Glowing cyan emitter tips, y 530..600.
    tips = None
    for k, sx in enumerate((1, -1)):
        tip = s3d.at(s3d.extrude(f"emitter_tip_{k}", s3d.polygon(8, 120), 70),
                     ry=90, rz=90, x=250 * sx, y=530, z=320)
        tips = tip if tips is None else s3d.join(tips, tip)
    parts.append(s3d.material(tips, *CYAN, emission=2.0))

    # Rear breech blocks behind the yoke.
    breeches = None
    for k, sx in enumerate((1, -1)):
        breech = s3d.at(s3d.box(f"breech_block_{k}", 200, 140, 200),
                        x=250 * sx, y=-530, z=220)
        breeches = breech if breeches is None else s3d.join(breeches, breech)
    parts.append(s3d.material(breeches, *DARK))

    # Safety-orange stripes on the yoke cheeks.
    stripes = None
    for k, sx in enumerate((1, -1)):
        stripe = s3d.at(s3d.box(f"side_stripe_{k}", 20, 280, 140),
                        x=230 * sx, y=0, z=270)
        stripes = stripe if stripes is None else s3d.join(stripes, stripe)
    parts.append(s3d.material(stripes, *ORANGE))

    # Chamfered cupola, z 430..540.
    cupola = s3d.at(s3d.chamfer(s3d.box("cupola", 280, 280, 110),
                                30, "top side"), z=430)
    parts.append(s3d.material(cupola, *DARK))

    return s3d.assembly("sf_turret_double", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_turret_double.glb")
