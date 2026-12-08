"""Vintage mall coin-op photo booth with privacy curtain and chrome stool."""
import sand3d as s3d

RED = ("painted_metal", "#9E2E26")
CURTAIN = ("fabric", "#2A2D32")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#CDE4EA")
LIGHT = ("light", "#FFE49A")

WIDTH = 980
DEPTH = 1320
HEIGHT = 2050


def build():
    parts = []
    # Base plinth (z=0..120)
    plinth = s3d.at(s3d.material(s3d.box("booth_plinth", WIDTH, DEPTH, 120), *RED), z=0)
    parts.append(plinth)

    # Back wall (z=120..2050)
    back_wall = s3d.at(s3d.material(s3d.box("booth_back_wall", WIDTH, 80, 1930), *RED), y=620, z=120)
    parts.append(back_wall)

    # Left wall (x=-450)
    left_wall = s3d.at(s3d.material(s3d.box("booth_left_wall", 80, 1160, 1930), *RED), x=-450, y=-40, z=120)
    parts.append(left_wall)

    # Right front wall + glass flash window (x=+450)
    right_front = s3d.at(s3d.material(s3d.box("booth_right_front", 80, 420, 1930), *RED), x=450, y=410, z=120)
    right_back = s3d.at(s3d.material(s3d.box("booth_right_back", 80, 280, 1930), *RED), x=450, y=-520, z=120)
    right_sill = s3d.at(s3d.material(s3d.box("booth_right_sill", 80, 620, 420), *RED), x=450, y=-80, z=120)
    right_lintel = s3d.at(s3d.material(s3d.box("booth_right_lintel", 80, 620, 320), *RED), x=450, y=-80, z=1730)
    flash_glass = s3d.at(s3d.material(s3d.box("flash_window_glass", 24, 620, 1190), *GLASS), x=450, y=-80, z=540)
    parts.extend([right_front, right_back, right_sill, right_lintel, flash_glass])

    # Front header canopy (z=1730..2050)
    header = s3d.at(s3d.material(s3d.box("booth_front_header", WIDTH, 120, 320), *RED), y=-600, z=1730)
    parts.append(header)

    # Interior chrome swivel stool seated on plinth (z=120..560)
    with s3d.facets(10):
        stool_base = s3d.at(s3d.material(s3d.cylinder("stool_chrome_base", 280, 30), *CHROME), x=0, y=180, z=120)
        stool_post = s3d.at(s3d.material(s3d.cylinder("stool_chrome_post", 60, 320), *CHROME), x=0, y=180, z=150)
        stool_seat = s3d.at(s3d.material(s3d.cylinder("stool_chrome_seat", 340, 90), *CHROME), x=0, y=180, z=470)
        parts.extend([stool_base, stool_post, stool_seat])

    # Open side entry draped with privacy curtain (x=+450, y=-180..+200)
    curtain = s3d.at(s3d.material(s3d.box("privacy_curtain", 40, 380, 1580), *CURTAIN), x=410, y=10, z=140)
    parts.append(curtain)

    # Exterior photo chute protruding on -X side (total X = 980 mm)
    chute = s3d.at(s3d.material(s3d.box("photo_chute_box", 100, 260, 180), *RED), x=-540, y=-200, z=860)
    chute_lip = s3d.at(s3d.material(s3d.box("photo_chute_lip", 100, 280, 30), *CHROME), x=-540, y=-200, z=840)
    parts.extend([chute, chute_lip])

    return s3d.assembly("arcade_retro_photo_booth", *parts)
