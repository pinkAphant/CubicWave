"""Cookout grilled-corn & burger platter with enamel tray, 4 corn cobs, 2 buns, ketchup."""
import sand3d as s3d

TRAY = ("painted_metal", "#EAE4DC")
CORN = ("plastic", "#FFD828")
BUN = ("ceramic", "#B8783C")
KETCHUP = ("plastic", "#D82228")


def build():
    parts = []
    tray = s3d.box("enamel_platter_tray", 480, 340, 24)
    tray = s3d.chamfer(tray, 8, edges="all")
    parts.append(s3d.material(s3d.at(tray, z=0), *TRAY))

    with s3d.facets(8):
        for i in range(4):
            cob = s3d.cylinder(f"corn_cob_{i}", 44, 160)
            parts.append(s3d.material(s3d.at(cob, x=-170 + i * 56, y=-10, z=24), *CORN))

        for i, bx in enumerate((120, 190)):
            bun = s3d.cylinder(f"burger_bun_{i}", 64, 44)
            parts.append(s3d.material(s3d.at(bun, x=bx, y=80, z=24), *BUN))

        bottle = s3d.cylinder("ketchup_bottle", 56, 116)
        parts.append(s3d.material(s3d.at(bottle, x=170, y=-80, z=24), *KETCHUP))

    return s3d.assembly("sd_corn_roaster_picnic_corn_platter", *parts)
