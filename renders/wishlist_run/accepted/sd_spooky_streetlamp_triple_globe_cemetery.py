"""Triple-globe cemetery lamp post with eerie green glass globes (680x420x2450 mm)."""
import sand3d as s3d

IRON = ("painted_metal", "#1E2126")
GLOBE = ("light", "#82FF8A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("base_step_1", 420, 120), *IRON))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_step_2", 300, 100), *IRON), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_shaft", 90, 1900), *IRON), z=220))
        parts.append(s3d.at(s3d.material(s3d.sphere("globe_center", 220), *GLOBE), z=2230))
        parts.append(s3d.at(s3d.material(s3d.sphere("globe_left", 200), *GLOBE), x=-240, z=2050))
        parts.append(s3d.at(s3d.material(s3d.sphere("globe_right", 200), *GLOBE), x=240, z=2050))
    parts.append(s3d.at(s3d.material(s3d.box("arm_left", 260, 40, 40), *IRON), x=-130, z=2130))
    parts.append(s3d.at(s3d.material(s3d.box("arm_right", 260, 40, 40), *IRON), x=130, z=2130))
    return s3d.assembly("sd_spooky_streetlamp_triple_globe_cemetery", *parts)
