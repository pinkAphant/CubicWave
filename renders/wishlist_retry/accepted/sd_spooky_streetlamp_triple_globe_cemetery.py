"""Triple-globe cemetery lamp post with eerie green glass globes (680x420x2450mm)."""
import sand3d as s3d

IRON = ("painted_metal", "#1E2126")
GLOBE = ("light", "#82FF8A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("base_step_1", 420, 100), *IRON))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_step_2", 300, 100), *IRON), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaft", 96, 2050), *IRON), z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("globe_center", 220), *GLOBE), z=2230))
        parts.append(s3d.at(s3d.material(s3d.sphere("globe_left", 220), *GLOBE), x=-230, z=2130))
        parts.append(s3d.at(s3d.material(s3d.sphere("globe_right", 220), *GLOBE), x=230, z=2130))
    parts.append(s3d.at(s3d.material(s3d.box("arm_left", 240, 40, 40), *IRON), x=-150, z=2140))
    parts.append(s3d.at(s3d.material(s3d.box("arm_right", 240, 40, 40), *IRON), x=150, z=2140))
    return s3d.assembly("sd_spooky_streetlamp_triple_globe_cemetery", *parts)
