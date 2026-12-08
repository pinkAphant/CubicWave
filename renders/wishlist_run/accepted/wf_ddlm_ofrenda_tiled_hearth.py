"""Talavera-tiled ofrenda hearth seated at z=0: ceramic altar base with copper incense bowl and pan de muerto platter."""
import sand3d as s3d

WIDTH = 1350
DEPTH = 640
HEIGHT = 1180

TILE_BLUE = ("ceramic", "#25548C")
TILE_YELLOW = ("ceramic", "#E8B838")
COPPER = ("copper", "#C0723C")
BREAD = ("oak", "#C88A48")


def build():
    parts = []
    # Stepped ceramic altar base (1350 x 640 x 420)
    base_1 = s3d.at(s3d.material(s3d.box("hearth_base_lower", WIDTH, DEPTH, 220), *TILE_BLUE), x=0, y=0, z=0)
    base_2 = s3d.at(s3d.material(s3d.box("hearth_base_upper", WIDTH - 60, DEPTH - 40, 200), *TILE_YELLOW), x=0, y=0, z=220)
    parts.extend([base_1, base_2])

    # Rear tiled chimney breast (z=420..1180)
    chimney = s3d.at(s3d.material(s3d.box("hearth_chimney", 720, 220, HEIGHT - 420), *TILE_BLUE), x=0, y=200, z=420)
    parts.append(chimney)

    # Yellow ceramic tile accents on chimney front
    for tx in (-220, 0, 220):
        tile = s3d.at(s3d.material(s3d.box(f"chimney_tile_{tx}", 140, 20, 140), *TILE_YELLOW), x=tx, y=84, z=680)
        parts.append(tile)

    # Copper incense bowl on left (-420)
    with s3d.facets(12):
        bowl = s3d.at(s3d.material(s3d.cone("copper_incense_bowl", 160, 110, d2=220), *COPPER), x=-420, y=-80, z=420)
        parts.append(bowl)

    # Pan de muerto platter on right (+420)
    with s3d.facets(12):
        platter = s3d.at(s3d.material(s3d.cylinder("pan_muerto_platter", 260, 24), *TILE_YELLOW), x=420, y=-80, z=420)
        loaf = s3d.at(s3d.material(s3d.sphere("pan_muerto_loaf", 180), *BREAD), x=420, y=-80, z=444)
        parts.extend([platter, loaf])

    return s3d.assembly("wf_ddlm_ofrenda_tiled_hearth", *parts)
