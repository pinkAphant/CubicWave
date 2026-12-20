"""Stylized low-poly MVP championship ring award statuette."""
import sand3d as s3d

WALNUT = ("walnut", "#583620")
BRASS = ("brass", "#e8c038")
GLASS = ("glass", "#b8e8ff")
VELVET = ("velvet", "#6d1a2b")


def build():
    parts = []
    with s3d.facets(12):
        # Octagonal walnut display plinth seated at z=0
        plinth = s3d.at(
            s3d.material(s3d.cylinder("walnut_display_plinth", 320, 80), *WALNUT),
            z=0,
        )
        velvet_cushion = s3d.at(
            s3d.material(s3d.cylinder("velvet_ring_cushion", 180, 36), *VELVET),
            z=80,
        )
        parts.extend([plinth, velvet_cushion])

        # Oversized faceted brass championship ring standing upright on cushion
        ring_band = s3d.at(
            s3d.material(s3d.torus("championship_brass_ring", 140, 36), *BRASS),
            z=160,
            rx=90,
        )
        ring_crown = s3d.at(
            s3d.material(s3d.box("ring_crown_setting", 96, 48, 48), *BRASS),
            y=-2,
            z=228,
        )
        ring_gem = s3d.at(
            s3d.material(s3d.cone("championship_ice_gem", 64, 72, d2=16), *GLASS),
            y=-2,
            z=276,
        )
        parts.extend([ring_band, ring_crown, ring_gem])

    return s3d.assembly("ev_award_statuette_mvp_ring_display", *parts)
