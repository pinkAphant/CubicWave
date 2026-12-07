"""Rolling municipal green 96-gallon wheeled curb trash tote (660x760x1120mm)."""
import sand3d as s3d

BODY = ("plastic", "#2A7B3F")
LID = ("plastic", "#1E2228")
ACC = ("painted_metal", "#CFD6DC")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Municipal wheeled curb trash tote with hinged lid and rear wheels
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_1", 220, 56), *RUBBER), x=-290, y=280, z=110, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_2", 220, 56), *RUBBER), x=290, y=280, z=110, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("body_low_3", 580, 620, 920), *BODY), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("lid_4", 620, 660, 86), *LID), z=1020))
    parts.append(s3d.at(s3d.material(s3d.cylinder("handle_5", 36, 520), *STEEL), y=340, z=980, ry=90))
    return s3d.assembly("dumpster_bin_wheelie_tote", *parts)
