"""Gargoyle Wall Torch Bracket 280x360x580 mm seated at z=0: sculpted `rock` (#5e6268) winged gargoyle bust gripping a `steel` (#2e3238) torch cup with `light` (#ff7822) flame (`s3d.facets(8)`)."""
import sand3d as s3d

ROCK = ("rock", "#5E6268")
STEEL = ("steel", "#2E3238")
FLAME = ("light", "#FF7822")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("garg_plinth", 280, 120, 60), *ROCK), y=120, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("garg_backplate", 240, 40, 320), *ROCK), y=160, z=60))
        parts.append(s3d.at(s3d.material(s3d.box("garg_body", 150, 150, 220), *ROCK), y=40, z=60))
        parts.append(s3d.at(s3d.material(s3d.box("garg_head", 110, 110, 110), *ROCK), y=-20, z=280))
        parts.append(s3d.at(s3d.material(s3d.wedge("garg_wing_l", 120, 40, 260), *ROCK), x=-110, y=60, z=120, rz=180))
        parts.append(s3d.at(s3d.material(s3d.wedge("garg_wing_r", 120, 40, 260), *ROCK), x=110, y=60, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("torch_cup", 90, 90), *STEEL), y=-120, z=300))
        parts.append(s3d.at(s3d.material(s3d.cone("torch_flame", 70, 190, d2=10), *FLAME), y=-120, z=390))
    return s3d.assembly("dungeon_light_gargoyle_bracket", *parts)
