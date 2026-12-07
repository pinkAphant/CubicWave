"""Harbor mooring bollard seated at z=0 (280x280x540mm):

square steel (#3a3f45) base flange plate 60mm thick, cylindrical cast-iron column shaft,
and wider flared mushroom cap.
"""
import sand3d as s3d

FLANGE_T = 60
SHAFT_D = 120
SHAFT_H = 360
CAP_D = 240
CAP_H = 180

STEEL = ("steel", "#3a3f45")
IRON = ("steel", "#454c54")


def build():
    flange = s3d.material(s3d.box("bollard_flange", 280, 280, FLANGE_T), *STEEL)
    shaft = s3d.material(s3d.at(s3d.cylinder("bollard_shaft", SHAFT_D, SHAFT_H), z=FLANGE_T), *IRON)
    cap = s3d.material(s3d.at(s3d.cone("bollard_cap", CAP_D, CAP_H, d2=160), z=FLANGE_T + SHAFT_H), *IRON)
    return s3d.group("quay_iron_bollard", flange, shaft, cap)
