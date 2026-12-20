"""Plumed Knight Full Helm 260x300x380 mm seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#8C96A0")
BRASS = ("brass", "#D8A84E")
CRIMSON = ("fabric", "#C8242C")


def build():
    parts = []
    with s3d.facets(10):
        # Collar ring seated at z=0
        collar = s3d.at(s3d.material(s3d.cylinder("helm_collar", 210, 24), *STEEL), z=0)
        # Domed greathelm shell with T-visor face slit
        shell = s3d.at(s3d.material(s3d.cylinder("helm_shell", 220, 210), *STEEL), z=24)
        slit_v = s3d.at(s3d.box("visor_slit_v", 26, 60, 110), y=-105, z=110)
        slit_h = s3d.at(s3d.box("visor_slit_h", 150, 60, 26), y=-105, z=150)
        shell = s3d.cut(shell, slit_v, slit_h)
        # Brass trim band
        band = s3d.at(s3d.material(s3d.cylinder("brass_trim_band", 232, 22), *BRASS), z=200)
        # Sweeping crimson horsehair crest plume
        plume_base = s3d.at(s3d.material(s3d.box("plume_base", 36, 140, 40), *CRIMSON), z=234)
        plume_sweep = s3d.at(s3d.material(s3d.box("plume_sweep", 32, 110, 110), *CRIMSON), y=45, z=270, rx=-22)
        parts.extend([collar, shell, band, plume_base, plume_sweep])
    return s3d.assembly("rpg_helm_plume_full", *parts)
