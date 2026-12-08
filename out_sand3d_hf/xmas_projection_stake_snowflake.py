"""Outdoor snowflake projector with a real ground spike and lens."""
import sand3d as s3d

PLASTIC = ("plastic", "#1e2226")
GLASS = ("glass", "#bae6fd")
LIGHT = ("light", "#38bdf8")


def build():
    with s3d.facets(8):
        spike = s3d.at(s3d.material(s3d.cone("pointed_ground_spike", 28, 150, d2=0), *PLASTIC), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("stake_stem", 20, 130), *PLASTIC), z=150)
        fork = s3d.at(s3d.material(s3d.box("pivot_yoke", 140, 22, 20), *PLASTIC), z=280)
        arms = [s3d.at(s3d.material(s3d.box(f"pivot_arm_{i}", 20, 60, 50), *PLASTIC), x=x, y=-20, z=260) for i, x in enumerate([-45, 45])]
        housing = s3d.at(s3d.material(s3d.cylinder("projector_housing", 100, 100), *PLASTIC), y=-20, z=270, rx=90)
        lens = s3d.at(s3d.material(s3d.cylinder("glass_projector_lens", 80, 12), *GLASS), y=-110, z=280, rx=90)
        rays = [
            s3d.at(s3d.material(s3d.box("snowflake_emitter_vertical", 12, 10, 80), *LIGHT), y=-121, z=280),
            s3d.at(s3d.material(s3d.box("snowflake_emitter_horizontal", 80, 12, 12), *LIGHT), y=-120, z=314),
        ]
    return s3d.assembly("xmas_projection_stake_snowflake", spike, stem, fork, *arms, housing, lens, *rays)
