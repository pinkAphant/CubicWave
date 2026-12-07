"""Horizontal glass-canopy Vault-Tec stasis sleeper chamber (1080x2260x1340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#385878")
TRIM = ("painted_metal", "#E0B432")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#42F0FF")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1080, 2260, 280), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_tub", 1040, 2220, 480), *BODY), z=280))
    parts.append(s3d.at(s3d.material(s3d.box("glass_canopy", 940, 1940, 440), *GLASS), z=760))
    parts.append(s3d.at(s3d.material(s3d.box("life_support_end", 1040, 340, 620), *TRIM), y=940, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("vitals_screen", 360, 24, 220), *GLOW), y=-1120, z=460))
    return s3d.assembly("medical_pod_stasis_horiz", *parts)
