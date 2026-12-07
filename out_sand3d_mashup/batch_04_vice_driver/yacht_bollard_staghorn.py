"""Angled staghorn harbor mooring bollard on steel deck flange (520x420x660mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#F4B400")
ACC = ("painted_metal", "#22262C")
TRIM = ("chrome", "#D4B483")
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
    parts.append(s3d.at(s3d.material(s3d.box("horn_l_7", 260, 120, 110), *BODY), x=-120, z=520, ry=-28))
    parts.append(s3d.at(s3d.material(s3d.box("horn_r_8", 260, 120, 110), *BODY), x=120, z=520, ry=28))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_coil_9", 270, 34), *ROPE), z=140))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_coil_10", 270, 34), *ROPE), z=188))
    return s3d.assembly("yacht_bollard_staghorn", *parts)
