"""Glowing-green fluid FEV specimen containment cylinder pod (1200x1200x2460mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#424A46")
TRIM = ("painted_metal", "#C89A28")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F4FA")
GLOW = ("light", "#52FF36")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_base", 1200, 260), *TRIM), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tube", 960, 1840), *GLASS), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("inner_glow_core", 288, 1780), *GLOW), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_crown", 1200, 220), *TRIM), z=2100))
        parts.append(s3d.at(s3d.material(s3d.dome("top_cap", 1032, 140), *BODY), z=2320))
    parts.append(s3d.at(s3d.material(s3d.box("rear_spine", 360, 280, 2180), *BODY), y=460, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("console_panel", 320, 120, 420), *STEEL), x=520, y=-180, z=980))
    return s3d.assembly("medical_pod_fev_tube", *parts)
