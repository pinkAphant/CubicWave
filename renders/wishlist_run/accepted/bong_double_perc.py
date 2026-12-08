"""Tall scientific glass double-chamber percolator water pipe with dual green tree-perc discs."""
import sand3d as s3d

GLASS = ("glass", "#d6eef4")
PERC = ("light", "#44e892")


def build():
    parts = []
    with s3d.facets(12):
        # Lower bulbous chamber (z=0..180)
        parts.append(s3d.at(s3d.material(s3d.sphere("lower_chamber", 148), *GLASS), z=0))
        # Lower neck (z=160..260)
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_neck", 48, 100), *GLASS), z=160))
        # Upper chamber (z=240..360)
        parts.append(s3d.at(s3d.material(s3d.sphere("upper_chamber", 116), *GLASS), z=240))
        # Upper neck (z=340..400)
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_neck", 36, 60), *GLASS), z=340))
        # Splash guard dome (z=390..420)
        parts.append(s3d.at(s3d.material(s3d.dome("splash_guard", 48, 30), *GLASS), z=390))

    with s3d.facets(8):
        # Dual internal green tree-perc discs
        parts.append(s3d.at(s3d.material(s3d.cylinder("perc_disc_1", 96, 10), *PERC), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("perc_disc_2", 76, 10), *PERC), z=270))

    return s3d.assembly("bong_double_perc", *parts)
