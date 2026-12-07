"""Vertical-axis Darrieus bow-blade rotor turbine with steel frame 1560x1560x3400 mm."""
import sand3d as s3d

FRAME = ("steel", "#3C4248")
BLADE = ("aluminium", "#B4BCC4")
GEN = ("painted_metal", "#3B5260")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_cross_x", 1400, 180, 90), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_cross_y", 180, 1400, 90), *FRAME), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gen_pod", 440, 560), *GEN), z=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_mast", 120, 2740), *FRAME), z=650))
    for ang in (0, 120, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_low_{ang}", 680, 50, 50), *FRAME), z=1180, rz=ang))
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_hi_{ang}", 680, 50, 50), *FRAME), z=2780, rz=ang))
    parts.append(s3d.at(s3d.material(s3d.box("v_blade_1", 60, 160, 1900), *BLADE), x=660, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("v_blade_2", 60, 160, 1900), *BLADE), x=-660, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("v_blade_3", 160, 60, 1900), *BLADE), y=660, z=1040))
    return s3d.assembly("turbine_darrieus_rotor", *parts)
