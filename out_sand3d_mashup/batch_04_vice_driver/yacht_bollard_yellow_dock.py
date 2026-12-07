"""Municipal safety-yellow cast-steel dock bollard with anchor chain ring (440x440x740mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#F4C400")
ACC = ("painted_metal", "#22262C")
TRIM = ("chrome", "#B8C2CC")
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
    parts.append(s3d.at(s3d.material(s3d.cylinder("mushroom_cap_7", 340, 110), *BODY), z=500))
    parts.append(s3d.at(s3d.material(s3d.dome("cap_dome_8", 320, 80), *BODY), z=610))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_coil_9", 270, 34), *ROPE), z=140))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_coil_10", 270, 34), *ROPE), z=188))
    return s3d.assembly("yacht_bollard_yellow_dock", *parts)
