"""Pastel ceramic tray of sugar-coated marshmallow chicks."""
import sand3d as s3d

WIDTH = 220
DEPTH = 160
HEIGHT = 55

CERAMIC = ("ceramic", "#faf7f2")
CHICK_COLORS = ("#fde047", "#f472b6", "#38bdf8")


def build():
    with s3d.facets(8):
        # Hollowed oval ceramic dish (220 x 160 x 24)
        dish_outer = s3d.extrude("ceramic_dish_outer", s3d.ellipse(220, 160), 24)
        dish_cav = s3d.at(s3d.extrude("ceramic_dish_cav", s3d.ellipse(196, 136), 18), z=8)
        dish = s3d.material(s3d.cut(dish_outer, dish_cav), *CERAMIC)

        parts = [dish]

        # 6 sculpted marshmallow chick silhouettes seated at z=8 inside dish
        chick_positions = [
            (-60, -32),
            (0, -36),
            (60, -32),
            (-42, 28),
            (18, 32),
            (68, 24),
        ]
        for idx, (cx, cy) in enumerate(chick_positions):
            hex_color = CHICK_COLORS[idx % len(CHICK_COLORS)]
            chick = s3d.at(
                s3d.material(s3d.sphere(f"marshmallow_chick_{idx + 1}", 36), "plastic", hex_color),
                x=cx,
                y=cy,
                z=8,
            )
            parts.append(chick)

    return s3d.assembly("easter_peeps_marshmallow_tray", *parts)
