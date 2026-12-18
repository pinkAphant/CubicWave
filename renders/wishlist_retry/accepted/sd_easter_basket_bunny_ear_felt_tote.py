"""Felt bunny-ear Easter egg-hunt tote with two tall pink-lined ears and colored eggs."""
import sand3d as s3d

FELT = ("fabric", "#EAE4D8")
PINK = ("fabric", "#F4A8C0")
EGG_GREEN = ("plastic", "#A8E68C")
EGG_PINK = ("plastic", "#F4A8C0")
EGG_BLUE = ("plastic", "#8CC8F4")
EGG_YEL = ("plastic", "#F8D848")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("felt_bucket", 240, 220), *FELT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("felt_rim", 260, 24), *FELT), z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("felt_liner", 220, 16), *PINK), z=210))

        # Two tall floppy bunny ears rising to z=420
        parts.append(s3d.at(s3d.material(s3d.box("bunny_ear_left", 44, 24, 200), *FELT), x=-75, y=0, z=220, ry=-8))
        parts.append(s3d.at(s3d.material(s3d.box("bunny_ear_pink_left", 24, 14, 160), *PINK), x=-75, y=-12, z=240, ry=-8))
        parts.append(s3d.at(s3d.material(s3d.box("bunny_ear_right", 44, 24, 200), *FELT), x=75, y=0, z=220, ry=8))
        parts.append(s3d.at(s3d.material(s3d.box("bunny_ear_pink_right", 24, 14, 160), *PINK), x=75, y=-12, z=240, ry=8))

        # Overflowing colored eggs (facets(6) to stay well under tri_budget)
        with s3d.facets(6):
            for i, (ex, ey, ez, mat) in enumerate([
                (-45, -30, 220, EGG_GREEN),
                (40, -35, 220, EGG_PINK),
                (0, 40, 220, EGG_BLUE),
                (-35, 25, 250, EGG_YEL),
                (35, 20, 250, EGG_GREEN),
            ]):
                parts.append(s3d.at(s3d.material(s3d.sphere(f"egg_{mat[1]}_{i}", 56), *mat), x=ex, y=ey, z=ez))

    return s3d.assembly("sd_easter_basket_bunny_ear_felt_tote", *parts)
