"""Novelty plastic lightning plasma globe seated at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#22252A")
GLASS = ("glass", "#D8EEF4")
LIGHT = ("light", "#A858FF")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("globe_base", 160, 48), *PLASTIC), z=0)
        neck = s3d.at(s3d.material(s3d.cylinder("globe_neck", 110, 24), *PLASTIC), z=48)
        sphere = s3d.at(s3d.material(s3d.sphere("plasma_glass_sphere", 188), *GLASS), z=72)
        electrode = s3d.at(s3d.material(s3d.sphere("plasma_electrode", 36), *LIGHT), z=150)
    return s3d.assembly("fx_plasma_globe_lamp", base, neck, sphere, electrode)
