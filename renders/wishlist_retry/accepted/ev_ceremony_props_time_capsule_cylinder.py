"""Stylized low-poly brushed stainless time-capsule cylinder on marble cradle."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
MARBLE = ("marble", "#DCD8D0")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    with s3d.facets(14):
        # Marble cradle base seated at z=0
        cradle = s3d.at(
            s3d.material(s3d.cylinder("marble_cradle_base", 480, 60), *MARBLE),
            z=0,
        )
        cradle_collar = s3d.at(
            s3d.material(s3d.cylinder("marble_cradle_collar", 360, 40), *MARBLE),
            z=60,
        )
        # Brushed stainless time-capsule cylinder
        capsule = s3d.at(
            s3d.material(s3d.cylinder("time_capsule_cylinder", 320, 680), *STEEL),
            z=100,
        )
        # Flange lid on top
        flange = s3d.at(
            s3d.material(s3d.cylinder("time_capsule_flange_lid", 360, 40), *STEEL),
            z=780,
        )
        # Brass bolt ring around flange
        bolt_ring = s3d.at(
            s3d.material(s3d.cylinder("flange_brass_bolt_ring", 380, 16), *BRASS),
            z=772,
        )
        # Top finial cap
        finial = s3d.at(
            s3d.material(s3d.cylinder("capsule_top_finial", 120, 100), *BRASS),
            z=820,
        )
        parts.extend([cradle, cradle_collar, capsule, flange, bolt_ring, finial])

    return s3d.assembly("ev_ceremony_props_time_capsule_cylinder", *parts)
