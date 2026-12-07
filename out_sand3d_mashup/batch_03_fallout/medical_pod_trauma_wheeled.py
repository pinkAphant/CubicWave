"""Wheeled military trauma-bay transport medical pod (1060x2140x1460mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4B583E")
TRIM = ("painted_metal", "#8A8C84")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#5EFF98")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1060, 2140, 280), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_tub", 1020, 2100, 480), *BODY), z=280))
    parts.append(s3d.at(s3d.material(s3d.box("glass_canopy", 920, 1820, 440), *GLASS), z=760))
    parts.append(s3d.at(s3d.material(s3d.box("life_support_end", 1020, 340, 620), *TRIM), y=880, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("vitals_screen", 360, 24, 220), *GLOW), y=-1060, z=460))
    return s3d.assembly("medical_pod_trauma_wheeled", *parts)
