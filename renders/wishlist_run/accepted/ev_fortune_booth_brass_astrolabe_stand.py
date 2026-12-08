"""Stylized low-poly brass astrolabe fortune stand on marble pedestal."""
import sand3d as s3d

MARBLE = ("marble", "#D8D4CC")
BRASS = ("brass", "#D4A83A")
GLOBE = ("painted_metal", "#2A5282")


def build():
    with s3d.facets(8):
        ped_base = s3d.at(s3d.material(s3d.cylinder("marble_pedestal_base", 760, 120), *MARBLE), z=0)
        ped_col = s3d.at(s3d.material(s3d.cylinder("marble_pedestal_column", 420, 680), *MARBLE), z=120)
        ped_cap = s3d.at(s3d.material(s3d.cylinder("marble_pedestal_cap", 560, 80), *MARBLE), z=800)

        # Armillary brass rings
        ring_outer = s3d.at(s3d.material(s3d.torus("armillary_outer_ring", 520, 28), *BRASS), z=1120, rx=90)
        ring_eq = s3d.at(s3d.material(s3d.torus("armillary_equator_ring", 480, 24), *BRASS), z=1120)
        ring_mer = s3d.at(s3d.material(s3d.torus("armillary_meridian_ring", 480, 24), *BRASS), z=1120, rx=90, rz=90)

        # Celestial globe + brass meridian stem
        globe = s3d.at(s3d.material(s3d.sphere("celestial_globe", 320), *GLOBE), z=960)
        stem = s3d.at(s3d.material(s3d.cylinder("brass_globe_stem", 60, 180), *BRASS), z=880)

    return s3d.assembly(
        "ev_fortune_booth_brass_astrolabe_stand",
        ped_base, ped_col, ped_cap, ring_outer, ring_eq, ring_mer, globe, stem,
    )
