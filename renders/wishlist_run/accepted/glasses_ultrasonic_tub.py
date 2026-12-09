"""Desktop ultrasonic jewelry and glasses cleaner tub with hinged lid."""
import sand3d as s3d

PLASTIC = ("plastic", "#EAECEF")
GLASS = ("glass", "#DCEEF5")
LIGHT = ("light", "#48C8FF")


def build():
    parts = []
    # Main tub body (195 x 108 x 62)
    tub_outer = s3d.at(s3d.material(s3d.box("tub_body", 195, 108, 62), *PLASTIC), z=0)
    tub_cav = s3d.at(s3d.box("tub_cavity", 171, 84, 52), z=14)
    tub = s3d.cut(tub_outer, tub_cav)
    parts.append(tub)

    # Clear hinged lid (z = 62..78)
    lid = s3d.at(s3d.material(s3d.box("clear_lid", 191, 104, 16), *GLASS), z=62)
    lid_grp = s3d.group("sonic_tub_lid_group", lid)
    parts.append(s3d.joint("sonic_tub_hinge", lid_grp, on=s3d.bbox(tub, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    # Glowing timer button on front (-Y)
    with s3d.facets(8):
        btn = s3d.at(s3d.material(s3d.cylinder("timer_button", 14, 10), *LIGHT), y=-52, z=32, rx=90)
        parts.append(btn)

    return s3d.assembly("glasses_ultrasonic_tub", *parts)
