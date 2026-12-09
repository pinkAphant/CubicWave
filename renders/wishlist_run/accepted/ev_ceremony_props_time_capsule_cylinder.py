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
            s3d.material(s3d.cylinder("marble_cradle", 480, 80), *MARBLE),
            z=0,
        )
        # Brushed stainless time-capsule cylinder
        capsule = s3d.at(
            s3d.material(s3d.cylinder("time_capsule_body", 360, 680), *STEEL),
            z=80,
        )
        # Flange lid on top
        lid = s3d.at(
            s3d.material(s3d.cylinder("capsule_flange_lid", 400, 60), *STEEL),
            z=760,
        )
        # Brass seal ring
        seal = s3d.at(
            s3d.material(s3d.cylinder("capsule_brass_seal", 380, 40), *BRASS),
            z=720,
        )
        parts.extend([cradle, capsule, lid, seal])

    return s3d.assembly("ev_ceremony_props_time_capsule_cylinder", *parts)
