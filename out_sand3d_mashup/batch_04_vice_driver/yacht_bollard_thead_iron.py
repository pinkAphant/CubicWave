"""Classic cast-iron T-head marina mooring bollard with anchor bolts (480x380x620mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#262A30")
ACC = ("painted_metal", "#C8A464")
TRIM = ("chrome", "#D8DCE0")
ROPE = ("fabric", "#C8A97E")
STEEL = ("steel", "#262A30")


def build():
    parts = []
    # Heavy cast-metal dockside mooring bollard with flange bolts and head
    parts.append(s3d.material(s3d.cylinder("flange_1", 440, 60), *BODY))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bolt_2", 34, 78), *STEEL), x=-160))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bolt_3", 34, 78), *STEEL), x=160))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bolt_4", 34, 78), *STEEL), y=-160))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bolt_5", 34, 78), *STEEL), y=160))
    parts.append(s3d.at(s3d.material(s3d.cone("barrel_6", 260, 440, d2=220), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.cylinder("t_head_7", 170, 460), *BODY), z=500, ry=90))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_coil_8", 270, 34), *ROPE), z=140))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_coil_9", 270, 34), *ROPE), z=188))
    return s3d.assembly("yacht_bollard_thead_iron", *parts)
