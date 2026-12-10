"""Shenmue PS2-style yokosuka_plaster bay window unit seated at z=0."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
GLASS = ("glass", "#9ED0EC")
TERRA = ("ceramic", "#8C4230")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#3A7A38")


def build():
    parts = []
    # Warm cream plaster wall with true cut window opening
    wall = s3d.box("plaster_wall", 500, 1350, 1400)
    opening = s3d.at(s3d.box("window_cut", 600, 860, 760), x=0, y=0, z=320)
    wall = s3d.cut(wall, opening)
    parts.append(s3d.material(wall, *PLASTER))

    # Projecting dark hinoki bay window frame + sill planter box
    parts.append(s3d.at(s3d.material(s3d.box("bay_sill_box", 480, 920, 120), *HINOKI), x=260, y=0, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("bay_soil", 380, 820, 40), *SOIL), x=280, y=0, z=410))
    parts.append(s3d.at(s3d.material(s3d.box("bay_glass", 24, 780, 620), *GLASS), x=120, y=0, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_l", 60, 60, 680), *HINOKI), x=120, y=-420, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_r", 60, 60, 680), *HINOKI), x=120, y=420, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_top", 60, 900, 60), *HINOKI), x=120, y=0, z=1040))

    # Projecting tiled mini-roof over bay
    roof = s3d.at(s3d.material(s3d.box("bay_mini_roof", 420, 980, 60), *TERRA), x=320, y=0, z=1120)
    parts.append(roof)

    # Planter shrubs rooted into soil bed
    with s3d.facets(8):
        for i, sy in enumerate((-240, 0, 240)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"shrub_{i}", 140), *LEAF), x=320, y=sy, z=440))

    return s3d.assembly("shenmue_yoko_bay_window_unit", *parts)
