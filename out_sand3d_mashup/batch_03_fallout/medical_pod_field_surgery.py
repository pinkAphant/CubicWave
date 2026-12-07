"""Weathered wasteland steel field-surgery operating table (960x2040x1520mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6E5846")
TRIM = ("painted_metal", "#3E4442")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#FFE07A")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 729, 1305, 560), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bed_cradle", 960, 2040, 240), *BODY), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("mattress_pad", 840, 1880, 90), *TRIM), z=800))
    parts.append(s3d.at(s3d.material(s3d.box("head_arch", 1040, 340, 840), *TRIM), y=640, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("scanner_ring", 880, 240, 140), *GLOW), y=120, z=1260))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("surg_arm_l", 44, 480), *CHROME), x=-360, y=120, z=900, ry=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("surg_arm_r", 44, 480), *CHROME), x=360, y=120, z=900, ry=-24))
    return s3d.assembly("medical_pod_field_surgery", *parts)
