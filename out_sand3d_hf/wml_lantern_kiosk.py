"""Garden festival watermelon-lantern post with octagonal stone plinth, walnut bracket arm, brass caps, and ribbed glowing melon globe."""
import math
import sand3d as s3d

ROCK = ("rock", "#6B7075")
WALNUT = ("walnut", "#5E3A20")
BRASS = ("brass", "#D8A84E")
LIGHT = ("light", "#FFBF4D")
RIND_DARK = ("painted_metal", "#1F5E2E")


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("stone_plinth", 320, 100), *ROCK), z=0)
        parts.append(plinth)

    with s3d.facets(12):
        post = s3d.at(s3d.material(s3d.cylinder("walnut_post", 96, 1180), *WALNUT), z=100)
        collar = s3d.at(s3d.material(s3d.cylinder("brass_post_collar", 124, 36), *BRASS), z=1280)
        parts.extend([post, collar])

    arm = s3d.at(s3d.material(s3d.box("cantilever_bracket_arm", 64, 340, 56), *WALNUT), y=-130, z=1216)
    hang_rod = s3d.at(s3d.material(s3d.box("brass_hang_rod", 20, 20, 110), *BRASS), y=-260, z=1114)
    parts.extend([arm, hang_rod])

    with s3d.facets(12):
        top_cap = s3d.at(s3d.material(s3d.cone("lantern_brass_cap", 160, 46, d2=60), *BRASS), y=-260, z=1068)
        globe = s3d.at(s3d.material(s3d.sphere("melon_lantern_globe", 240), *LIGHT), y=-260, z=836)
        bot_cap = s3d.at(s3d.material(s3d.cylinder("lantern_bottom_cap", 110, 32), *BRASS), y=-260, z=808)
        tassel = s3d.at(s3d.material(s3d.cone("lantern_tassel_finial", 48, 64, d2=14), *RIND_DARK), y=-260, z=744)
        parts.extend([top_cap, globe, bot_cap, tassel])

    for i in range(6):
        ang = i * 60
        rad = math.radians(ang)
        rx = int(round(118 * math.sin(rad)))
        ry = int(round(-260 - 118 * math.cos(rad)))
        parts.append(s3d.at(s3d.material(s3d.box(f"lantern_rind_rib_{i}", 18, 18, 170), *RIND_DARK), x=rx, y=ry, z=870, rz=ang))

    return s3d.assembly("wml_lantern_kiosk", *parts)
