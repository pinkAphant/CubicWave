"""Obsidian Horned Sallet 270x340x330 mm seated at z=0: swept-tail dark rock helmet with copper visor rim and swept back-swept fins."""
import sand3d as s3d

ROCK = ("rock", "#24262E")
COPPER = ("copper", "#C46E38")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("collar_ring", 220, 24), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("sallet_dome", 220, 150), *ROCK), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("visor_rim", 236, 22), *COPPER), z=96))
        parts.append(s3d.at(s3d.material(s3d.box("visor_slit", 120, 24, 26), *COPPER), y=-108, z=118))
        parts.append(s3d.at(s3d.material(s3d.box("swept_fin_l", 18, 150, 26), *COPPER), x=-96, y=60, z=150, rx=-24))
        parts.append(s3d.at(s3d.material(s3d.box("swept_fin_r", 18, 150, 26), *COPPER), x=96, y=60, z=150, rx=-24))
        parts.append(s3d.at(s3d.material(s3d.box("swept_tail", 44, 170, 24), *COPPER), y=130, z=120, rx=18))
    return s3d.assembly("rpg_helm_obsidian_sallet", *parts)
