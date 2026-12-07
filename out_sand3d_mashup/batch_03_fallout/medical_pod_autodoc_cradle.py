"""Reclined retro-futuristic Auto-Doc robotic surgical cradle (1040x2180x1680mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D4D2C8")
TRIM = ("painted_metal", "#486B64")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#52FF9A")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 790, 1395, 560), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bed_cradle", 1040, 2180, 240), *BODY), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("mattress_pad", 920, 2020, 90), *TRIM), z=800))
    parts.append(s3d.at(s3d.material(s3d.box("head_arch", 1120, 340, 1000), *TRIM), y=710, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("scanner_ring", 960, 240, 140), *GLOW), y=120, z=1420))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("surg_arm_l", 44, 480), *CHROME), x=-400, y=120, z=1060, ry=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("surg_arm_r", 44, 480), *CHROME), x=400, y=120, z=1060, ry=-24))
    return s3d.assembly("medical_pod_autodoc_cradle", *parts)
