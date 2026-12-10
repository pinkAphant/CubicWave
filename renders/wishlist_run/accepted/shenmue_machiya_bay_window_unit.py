"""Real projecting wooden bay window with sill planter box, mullions, and tiled mini-roof."""
import sand3d as s3d

YAKISUGI = ("walnut", "#262528")
SHOJI = ("light", "#f2ead8")
TILE = ("painted_metal", "#34383F")
PINE = ("pine", "#B88A54")

WIDTH = 1400
DEPTH = 500
HEIGHT = 1400


def build():
    parts = []
    # Lower solid yakisugi apron wall (z=0..620)
    apron = s3d.at(s3d.material(s3d.box("bay_apron_wall", WIDTH, DEPTH, 620), *YAKISUGI), z=0)
    parts.append(apron)

    # Projecting wooden bay window frame (z=620..1280)
    post_l = s3d.at(s3d.material(s3d.box("bay_post_l", 70, DEPTH, 660), *YAKISUGI), x=-665, z=620)
    post_r = s3d.at(s3d.material(s3d.box("bay_post_r", 70, DEPTH, 660), *YAKISUGI), x=665, z=620)
    mullion_l = s3d.at(s3d.material(s3d.box("bay_mullion_l", 44, 44, 660), *YAKISUGI), x=-220, z=620)
    mullion_r = s3d.at(s3d.material(s3d.box("bay_mullion_r", 44, 44, 660), *YAKISUGI), x=220, z=620)
    transom = s3d.at(s3d.material(s3d.box("bay_transom", WIDTH, 60, 56), *YAKISUGI), z=1224)
    parts.extend([post_l, post_r, mullion_l, mullion_r, transom])

    # Glowing warm shoji paper panes
    pane_l = s3d.at(s3d.material(s3d.box("bay_shoji_l", 400, 20, 580), *SHOJI), x=-442, z=630)
    pane_c = s3d.at(s3d.material(s3d.box("bay_shoji_c", 396, 20, 580), *SHOJI), x=0, z=630)
    pane_r = s3d.at(s3d.material(s3d.box("bay_shoji_r", 400, 20, 580), *SHOJI), x=442, z=630)
    parts.extend([pane_l, pane_c, pane_r])

    # Projecting sill planter box + pine trim ledge
    planter = s3d.at(s3d.material(s3d.box("sill_planter_box", 1100, 220, 140), *PINE), y=-340, z=480)
    sill = s3d.at(s3d.material(s3d.box("sill_ledge", WIDTH, DEPTH + 80, 40), *YAKISUGI), y=-40, z=600)
    parts.extend([planter, sill])

    # Sloped tiled mini-roof overhang (z=1280..1400)
    roof = s3d.at(s3d.material(s3d.box("bay_mini_roof", WIDTH + 80, DEPTH + 160, 120), *TILE), z=1280)
    parts.append(roof)

    return s3d.assembly("shenmue_machiya_bay_window_unit", *parts)
