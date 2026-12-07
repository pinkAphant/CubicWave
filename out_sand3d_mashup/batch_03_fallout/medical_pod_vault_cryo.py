"""Upright Vault-111 pressurized glass-cylinder cryo-pod (1180x1180x2340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D8DDD8")
TRIM = ("painted_metal", "#2E5482")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#48E8FF")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_base", 1180, 260), *TRIM), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tube", 944, 1720), *GLASS), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("inner_glow_core", 283, 1660), *GLOW), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_crown", 1180, 220), *TRIM), z=1980))
        parts.append(s3d.at(s3d.material(s3d.dome("top_cap", 1014, 140), *BODY), z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("rear_spine", 360, 280, 2060), *BODY), y=450, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("console_panel", 320, 120, 420), *STEEL), x=510, y=-180, z=980))
    return s3d.assembly("medical_pod_vault_cryo", *parts)
