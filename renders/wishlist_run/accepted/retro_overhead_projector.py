"""1980s classroom overhead transparency projector seated at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#cfc6b2")
GLASS = ("glass", "#d8eef4")
CHROME = ("chrome", "#cfd6dc")
LIGHT = ("light", "#fff8e4")


def build():
    parts = []
    # Base cube with recessed glass stage
    base = s3d.at(s3d.material(s3d.box("projector_base", 380, 380, 220), *PLASTIC), z=0)
    base = s3d.cut(base, s3d.at(s3d.box("stage_cavity", 260, 260, 40), z=190))
    parts.append(base)
    parts.append(s3d.at(s3d.material(s3d.box("fresnel_stage", 250, 250, 20), *GLASS), z=190))

    # Side chrome focus post
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("focus_post", 24, 240), *CHROME), x=150, y=150, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("focus_knob", 48, 24), *CHROME), x=150, y=150, z=460))

    # Cantilevered mirror head arm + glowing lamp head
    parts.append(s3d.at(s3d.material(s3d.box("mirror_arm", 40, 40, 320), *PLASTIC), x=-150, y=150, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("mirror_head", 180, 180, 140), *PLASTIC), x=-100, y=0, z=540))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_glow", 120, 120, 20), *LIGHT), x=-100, y=0, z=520))

    return s3d.assembly("retro_overhead_projector", *parts)
