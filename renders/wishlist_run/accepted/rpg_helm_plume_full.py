"""Plumed Knight Full Helm 260x300x380 mm seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#8C96A0")
BRASS = ("brass", "#D8A84E")
CRIMSON = ("fabric", "#C8242C")


def build():
    parts = []
    with s3d.facets(10):
        # Collar ring at z=0
        collar = s3d.at(s3d.material(s3d.cylinder("helm_collar", 220, 24), *STEEL), z=0)
        # Domed greathelm shell (hollowed)
        dome_outer = s3d.at(s3d.material(s3d.cylinder("helm_dome", 240, 220), *STEEL), z=24)
        dome_cut = s3d.at(s3d.cylinder("helm_dome_cut", 204, 200), z=44)
        dome = s3d.cut(dome_outer, dome_cut)
        # Brass trim band
        band = s3d.at(s3d.material(s3d.cylinder("brass_trim_band", 252, 26), *BRASS), z=110)
        # T-visor face slit (dark recessed plate)
        visor = s3d.at(s3d.material(s3d.box("t_visor_slit", 140, 24, 110), *STEEL), y=-114, z=90)
        # Sweeping crimson horsehair crest plume
        plume_base = s3d.at(s3d.material(s3d.box("plume_holder", 36, 120, 40), *BRASS), z=230)
        plume = s3d.at(s3d.material(s3d.cone("crimson_plume", 70, 150, d2=16), *CRIMSON), z=230)
        parts.extend([collar, dome, band, visor, plume_base, plume])
    return s3d.assembly("rpg_helm_plume_full", *parts)
