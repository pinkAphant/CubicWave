import sand3d as s3d

WIDTH = 185
DEPTH = 95
HEIGHT = 14
LEATHER = ("leather", "#3A302B")
ALUMINIUM = ("aluminium", "#9AA1AA")
RUBBER = ("rubber", "#26282C")


def build():
    bezel = s3d.at(s3d.material(
        s3d.chamfer(s3d.box("chamfered_aluminium_perimeter_bezel", 185, 95, 10), 2), *ALUMINIUM), z=0)
    bezel = s3d.cut(bezel, s3d.at(
        s3d.box("usb_c_side_recess_cutter", 22, 16, 10), x=89, y=0, z=2))
    parts = [bezel]
    for tag, x in (("left", -45), ("right", 45)):
        parts.append(s3d.at(s3d.material(
            s3d.box(f"{tag}_stitched_leather_charging_pad", 76, 75, 10), *LEATHER), x=x, z=4))
    return s3d.assembly("qi_charger_dual_pad", *parts)
