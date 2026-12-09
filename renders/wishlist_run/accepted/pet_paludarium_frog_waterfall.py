"""Tall tropical dart-frog paludarium with mossy rock wall and water pool."""
import sand3d as s3d

GLASS = ("glass", "#e6f4fa")
MOSS = ("moss", "#2e6b34")
WATER = ("water", "#9be0fa")
BARK = ("bark", "#5a3820")
LEAF = ("leaf", "#1f7a38")
ROCK = ("rock", "#5c6068")


def build():
    parts = []
    # Glass tank base, 4 corner posts, and top rim
    parts.append(s3d.at(s3d.material(s3d.box("tank_base", 450, 450, 24), *GLASS), z=0))
    for i, (px, py) in enumerate(((-213, -213), (213, -213), (-213, 213), (213, 213))):
        parts.append(s3d.at(s3d.material(s3d.box(f"tank_post_{i}", 24, 24, 596), *GLASS), x=px, y=py, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tank_rim", 450, 450, 20), *GLASS), z=600))

    # Water pool and mossy rock wall
    parts.append(s3d.at(s3d.material(s3d.box("water_pool", 402, 402, 110), *WATER), z=24))
    parts.append(s3d.at(s3d.material(s3d.box("rock_wall", 402, 120, 420), *ROCK), y=160, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("moss_wall", 380, 32, 380), *MOSS), y=94, z=44))

    # Bark branch and leafy bromeliads
    parts.append(s3d.at(s3d.material(s3d.box("bark_branch", 320, 48, 36), *BARK), x=-20, y=20, z=280, ry=-18))
    with s3d.facets(6):
        for i, (bx, by, bz) in enumerate(((-110, 20, 290), (0, 20, 310), (110, 20, 270))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"bromeliad_{i}", 56, 90, d2=18), *LEAF), x=bx, y=by, z=bz))

    return s3d.assembly("pet_paludarium_frog_waterfall", *parts)
