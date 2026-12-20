"""Crystal Prism Focus Pedestal 620x620x1520 mm seated at z=0: rock octagonal column topped with a brass swivel cradle aiming a faceted light prism beam (s3d.facets(8))."""
import sand3d as s3d

ROCK = ("rock", "#5A5E66")
BRASS = ("brass", "#D8A84E")
BEAM = ("light", "#FF48B8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 620, 120), *ROCK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_collar", 420, 80), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 260, 920), *ROCK), z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cradle_ring", 340, 60), *BRASS), z=1120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("prism_beam", 150, 340), *BEAM), z=1180))
        parts.append(s3d.at(s3d.material(s3d.cone("prism_tip", 150, 120, d2=0), *BEAM), z=1520 - 120))
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_arm_{i}", 40, 60, 220), *BRASS), x=sx * 150, z=1140))
    return s3d.assembly("arcane_crystal_laser_pedestal", *parts)
