"""Enclave obsidian-steel upright decontamination shower pod (1240x1240x2400mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#252930")
TRIM = ("painted_metal", "#4F5964")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#38F2FF")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_base", 1240, 260), *TRIM), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tube", 992, 1780), *GLASS), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("inner_glow_core", 297, 1720), *GLOW), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_crown", 1240, 220), *TRIM), z=2040))
        parts.append(s3d.at(s3d.material(s3d.dome("top_cap", 1066, 140), *BODY), z=2260))
    parts.append(s3d.at(s3d.material(s3d.box("rear_spine", 360, 280, 2120), *BODY), y=480, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("console_panel", 320, 120, 420), *STEEL), x=540, y=-180, z=980))
    return s3d.assembly("medical_pod_enclave_decon", *parts)
