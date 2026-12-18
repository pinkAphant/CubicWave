"""Plywood backyard skate quarter-pipe ramp with steel coping (1220x1400x920 mm)."""
import sand3d as s3d

PINE = ("pine", "#c6935a")
OAK = ("oak", "#8c522b")
CHROME = ("chrome", "#d8dee6")


def build():
    parts = []
    # Curved quarter-pipe transition deck (lofted along X)
    with s3d.facets(8):
        sec0 = s3d.at(s3d.ellipse(1200, 120), y=-620, z=60)
        sec1 = s3d.at(s3d.ellipse(1200, 120), y=-300, z=220)
        sec2 = s3d.at(s3d.ellipse(1200, 120), y=0, z=560)
        sec3 = s3d.at(s3d.ellipse(1200, 120), y=200, z=860)
        transition = s3d.material(s3d.loft("transition_deck", sec0, sec1, sec2, sec3), *PINE)
        parts.append(transition)
    # Rear platform deck
    parts.append(s3d.material(s3d.at(s3d.box("rear_platform_deck", 1200, 500, 60), y=450, z=860), *PINE))
    # Side walls
    parts.append(s3d.material(s3d.at(s3d.box("side_wall_left", 40, 1400, 920), x=-590, z=0), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("side_wall_right", 40, 1400, 920), x=590, z=0), *OAK))
    # Round steel coping pipe at the lip
    with s3d.facets(8):
        coping = s3d.material(s3d.wire("steel_coping_pipe", [(-580, 200, 880), (580, 200, 880)], 40), *CHROME)
        parts.append(coping)
    return s3d.assembly("hobby_skate_quarter_pipe_ramp", *parts)
