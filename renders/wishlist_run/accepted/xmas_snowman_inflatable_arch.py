"""Giant yard inflatable snowman and Santa archway with lit banner."""
import sand3d as s3d

WIDTH = 2400
DEPTH = 820
HEIGHT = 2200

BLACK = ("plastic", "#22252A")
SNOW = ("snow", "#FAF7F2")
RED = ("velvet", "#C92A2A")
GOLD = ("light", "#FFE45E")
GREEN = ("plastic", "#1F6B3B")
ORANGE = ("plastic", "#E8752A")


def build():
    parts = []
    with s3d.facets(8):
        # Anchored blower box seated at z=0
        blower = s3d.at(s3d.material(s3d.box("inflatable_blower_box", 420, 360, 240), *BLACK), y=220, z=0)
        parts.append(blower)

        # Twin plump character columns (snowman left, Santa right)
        for side, cx, mat, hat_mat in [
            ("left", -820, SNOW, RED),
            ("right", 820, RED, SNOW),
        ]:
            base = s3d.at(s3d.material(s3d.sphere(f"{side}_body_base", 760), *mat), x=cx, y=-40, z=0)
            mid = s3d.at(s3d.material(s3d.sphere(f"{side}_body_mid", 580), *mat), x=cx, y=-40, z=620)
            head = s3d.at(s3d.material(s3d.sphere(f"{side}_head", 420), *mat), x=cx, y=-40, z=1120)
            hat = s3d.at(s3d.material(s3d.cylinder(f"{side}_hat", 420, 180), *hat_mat), x=cx, y=-40, z=1480)
            parts.extend([base, mid, head, hat])

        # Overhead arching banner beam connecting columns at z=1820..2200
        arch_beam = s3d.at(s3d.material(s3d.box("overhead_arch_beam", 2400, 260, 380), *GOLD), y=-40, z=1820)
        parts.append(arch_beam)

        # Snowman carrot nose & Santa belt accents
        nose = s3d.at(s3d.material(s3d.cone("snowman_carrot_nose", 80, 140, d2=20), *ORANGE), x=-820, y=-240, z=1300, rx=90)
        belt = s3d.at(s3d.material(s3d.box("santa_belt", 520, 520, 80), *BLACK), x=820, y=-40, z=820)
        parts.extend([nose, belt])

    return s3d.assembly("xmas_snowman_inflatable_arch", *parts)
