"""Classic brass banker's desk lamp with emerald glass shade (265x165x365 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D6AF4A")
EMERALD = ("glass", "#2A7A42")
LIGHT = ("light", "#FFE28A")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("base_step_1", 165, 22), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_step_2", 120, 20), *BRASS), z=22))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 70, 16), *BRASS), z=42))
        parts.append(s3d.at(s3d.material(s3d.cylinder("curved_arm", 16, 200), *BRASS), z=58))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pull_chain_bead", 14, 26), *BRASS), x=45, z=120))
        shade = s3d.extrude("emerald_shade", s3d.ellipse(265, 130), 95)
        shade = s3d.cut(shade, s3d.at(s3d.box("shade_open", 245, 110, 80), z=-5))
        parts.append(s3d.at(s3d.material(shade, *EMERALD), z=270))
        parts.append(s3d.at(s3d.material(s3d.box("glow_bar", 200, 40, 12), *LIGHT), z=272))
    return s3d.assembly("lamp_bankers_green", *parts)
