"""Twin-arm automated wasteland triage medical pod (1320x1980x1840mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#C8C6BC")
TRIM = ("painted_metal", "#B8342A")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#FF6852")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 1003, 1267, 560), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bed_cradle", 1320, 1980, 240), *BODY), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("mattress_pad", 1200, 1820, 90), *TRIM), z=800))
    parts.append(s3d.at(s3d.material(s3d.box("head_arch", 1400, 340, 1160), *TRIM), y=610, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("scanner_ring", 1240, 240, 140), *GLOW), y=120, z=1580))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("surg_arm_l", 44, 480), *CHROME), x=-540, y=120, z=1220, ry=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("surg_arm_r", 44, 480), *CHROME), x=540, y=120, z=1220, ry=-24))
    return s3d.assembly("medical_pod_triage_arms", *parts)
