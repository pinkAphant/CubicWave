"""C12 3000x6000x3000 mm long smooth vert roll-in ramp with stepped concrete side walls."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#D6D2C6")
YELLOW = ("painted_metal", "#E5BA24")


def build():
    parts = []
    base_slab = s3d.at(s3d.material(s3d.box("rollin_base_slab", 3000, 6000, 180), *CONCRETE), z=0)
    parts.append(base_slab)

    for i in range(16):
        t = (i + 0.5) / 16.0
        s = t * t * (3 - 2 * t)
        py = round(-2600 + t * 5000)
        pz = round(180 + s * 2760)
        ds = 6 * t * (1 - t) * (2760 / 5000.0)
        rx_deg = round(math.degrees(math.atan(ds)))
        w_seg = 2280 if (i % 2 == 0) else 2260
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"chute_seg_{i}", w_seg, 420, 80), *CONCRETE),
                y=py, z=pz - 40, rx=-rx_deg,
            )
        )

    top_deck = s3d.at(s3d.material(s3d.box("rollin_top_deck", 2240, 700, 180), *CONCRETE), y=2650, z=2800)
    parts.append(top_deck)

    # Non-overlapping stepped cheek walls along Y on rollin_base_slab (no coplanar faces)
    step_specs = [
        (-2250, 1490, 740, 400),
        (-750, 1490, 1520, 390),
        (750, 1490, 2260, 380),
        (2250, 1490, 2780, 370),
    ]
    for side, wx in [("l", -1300), ("r", 1300)]:
        for i, (sy, sd, sh, sw) in enumerate(step_specs):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"cheek_{side}_{i}", sw, sd, sh), *CONCRETE), x=wx, y=sy, z=180)
            )
            parts.append(
                s3d.at(s3d.material(s3d.box(f"trim_{side}_{i}", sw - 8, sd - 8, 40), *YELLOW), x=wx, y=sy, z=180 + sh)
            )

    return s3d.assembly("c12_skate_rollin_mega_3x6", *parts)
