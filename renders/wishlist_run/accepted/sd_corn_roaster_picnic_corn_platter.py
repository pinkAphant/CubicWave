"""Cookout grilled-corn & burger platter with enamel tray, corn cobs, buns, and ketchup."""
import sand3d as s3d

TRAY = ("painted_metal", "#EAE4DC")
CORN = ("plastic", "#FFD828")
BUN = ("ceramic", "#B8783C")
KETCHUP = ("plastic", "#D82228")


def build():
    parts = []
    tray_outer = s3d.at(s3d.material(s3d.box("enamel_platter", 480, 340, 36), *TRAY), z=0)
    tray_cut = s3d.at(s3d.box("platter_cavity", 456, 316, 28), z=12)
    parts.append(s3d.cut(tray_outer, tray_cut))

    with s3d.facets(8):
        for i, cx in enumerate((-150, -75, 0, 75)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"corn_cob_{i}", 44, 180), *CORN), x=cx, y=-40, z=16, rx=90))

        for i, bx in enumerate((120, 180)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"burger_bun_{i}", 56, 48), *BUN), x=bx, y=60, z=16))

        parts.append(s3d.at(s3d.material(s3d.cylinder("ketchup_bottle", 56, 120), *KETCHUP), x=180, y=-60, z=16))
        parts.append(s3d.at(s3d.material(s3d.cone("ketchup_nozzle", 36, 24, d2=12), *KETCHUP), x=180, y=-60, z=116))

    return s3d.assembly("sd_corn_roaster_picnic_corn_platter", *parts)
