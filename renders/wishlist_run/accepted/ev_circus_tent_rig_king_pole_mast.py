"""Stylized low-poly circus tent king-pole mast with guy-ring collar and pulleys."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
STEEL = ("steel", "#3C4248")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    with s3d.facets(12):
        # Heavy 180 mm timber circus center pole (3800 mm tall)
        baseplate = s3d.at(s3d.material(s3d.cylinder("bolted_baseplate", 680, 48), *STEEL), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("guy_ring_collar", 260, 120), *STEEL), z=1400)
        pulley_block = s3d.at(s3d.material(s3d.cylinder("pulley_block", 220, 160), *BRASS), z=3480)
        pole = s3d.at(s3d.material(s3d.cylinder("timber_center_pole", 180, 3752), *PINE), z=48)
        parts.extend([baseplate, collar, pulley_block, pole])

    return s3d.assembly("ev_circus_tent_rig_king_pole_mast", *parts)
