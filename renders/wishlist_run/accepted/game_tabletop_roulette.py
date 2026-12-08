"""Casino-grade walnut tabletop roulette wheel with painted metal ring and brass turret."""
import sand3d as s3d

WALNUT = ("walnut", "#68442A")
RED = ("painted_metal", "#B83228")
BLACK = ("painted_metal", "#1E2024")
BRASS = ("brass", "#C9A24B")
IVORY = ("plastic", "#F2ECE0")

WIDTH = 310
DEPTH = 310
HEIGHT = 92


def build():
    parts = []
    with s3d.facets(12):
        # Octagonal walnut base seated at z=0
        base = s3d.at(
            s3d.material(s3d.extrude("walnut_roulette_base", s3d.polygon(8, WIDTH), 24), *WALNUT),
            z=0,
        )
        parts.append(base)

        # Painted metal numbered ring (hollowed cylinder)
        ring_outer = s3d.at(
            s3d.material(s3d.cylinder("roulette_numbered_ring", 276, 34), *RED),
            z=24,
        )
        ring_cut = s3d.at(
            s3d.cylinder("roulette_ring_cut", 216, 40),
            z=21,
        )
        ring = s3d.cut(ring_outer, ring_cut)
        parts.append(ring)

        # Inner walnut bowl floor connecting ring to center turret
        bowl = s3d.at(
            s3d.material(s3d.cylinder("roulette_inner_bowl", 220, 20), *WALNUT),
            z=24,
        )
        parts.append(bowl)

        # Brass center turret cone + spindle + ivory ball
        turret = s3d.at(
            s3d.material(s3d.cone("brass_center_turret", 76, 38, d2=24), *BRASS),
            z=44,
        )
        spindle = s3d.at(
            s3d.material(s3d.cylinder("brass_spindle", 16, 24), *BRASS),
            z=82,
        )
        ball = s3d.at(
            s3d.material(s3d.sphere("ivory_roulette_ball", 18), *IVORY),
            x=116,
            z=44,
        )
        parts.extend([turret, spindle, ball])

    return s3d.assembly("game_tabletop_roulette", *parts)
