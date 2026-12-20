"""Wooden tabletop parrot playgym stand with rope ladder and stainless bowls."""
import sand3d as s3d

OAK = ("oak", "#B58352")
BARK = ("bark", "#7A4824")
RED = ("fabric", "#D42626")
YELLOW = ("fabric", "#FFCA3A")
CHROME = ("chrome", "#DCE2E8")

WIDTH = 460
DEPTH = 340
HEIGHT = 480


def build():
    parts = []
    # Oak tray base (460 x 340 x 24 at z=0)
    tray = s3d.at(s3d.material(s3d.box("oak_tray_base", WIDTH, DEPTH, 24), *OAK), z=0)
    parts.append(tray)

    # Two vertical bark posts (left & right)
    with s3d.facets(8):
        post_l = s3d.at(s3d.material(s3d.cylinder("bark_post_left", 36, 420), *BARK), x=-180, y=40, z=24)
        post_r = s3d.at(s3d.material(s3d.cylinder("bark_post_right", 36, 420), *BARK), x=180, y=40, z=24)
        parts.extend([post_l, post_r])

        # Top crossbar at z=444..480
        crossbar = s3d.at(s3d.material(s3d.cylinder("top_crossbar", 36, 396), *BARK), x=-198, y=40, z=444, ry=90)
        parts.append(crossbar)

        # Mid perch bar at z=220
        mid_perch = s3d.at(s3d.material(s3d.cylinder("mid_perch_bar", 28, 360), *BARK), x=-180, y=40, z=220, ry=90)
        parts.append(mid_perch)

        # Hanging rope ladder rungs from crossbar
        for rx in (-60, 60):
            rope = s3d.at(s3d.material(s3d.cylinder(f"ladder_rope_{rx}", 8, 224), *BARK), x=rx, y=40, z=220)
            parts.append(rope)
        for rz in (220, 260, 300):
            rung = s3d.at(s3d.material(s3d.box(f"ladder_rung_{rz}", 120, 20, 16), *BARK), x=0, y=40, z=rz)
            parts.append(rung)

        # Two chrome food/water cups mounted on mid_perch_bar
        for cx, mat, nm in ((-110, CHROME, "water_cup"), (110, CHROME, "food_cup")):
            cup = s3d.at(s3d.material(s3d.cylinder(nm, 68, 48), *mat), x=cx, y=40, z=248)
            parts.append(cup)

        # Red and yellow chew toys hanging from crossbar
        for tx, mat, nm in ((-140, RED, "chew_toy_red"), (140, YELLOW, "chew_toy_yellow")):
            cord = s3d.at(s3d.material(s3d.cylinder(f"{nm}_cord", 8, 120), *BARK), x=tx, y=40, z=324)
            toy = s3d.at(s3d.material(s3d.sphere(nm, 44), *mat), x=tx, y=40, z=284)
            parts.extend([cord, toy])

    return s3d.assembly("pet_parrot_playgym_tabletop", *parts)
