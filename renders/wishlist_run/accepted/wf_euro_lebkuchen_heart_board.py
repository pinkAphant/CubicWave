"""European Lebkuchen heart display board with 6 iced gingerbread hearts."""
import sand3d as s3d

PINE = ("pine", "#C49B63")
OAK = ("oak", "#8A4F28")
RED_ICING = ("glossy_plastic", "#D42626")
WHITE_ICING = ("glossy_plastic", "#F4F2EC")
GREEN_ICING = ("glossy_plastic", "#2E7D4F")


def build():
    parts = []
    # Slatted pine backing frame (860 x 180 x 1180)
    for sx in (-410, 410):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_post_{sx}", 40, 40, 1180), *PINE), x=sx, y=70, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_rail_top", 860, 40, 40), *PINE), y=70, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("frame_rail_bot", 860, 40, 40), *PINE), y=70, z=0))
    for bz in (280, 620, 960):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{bz}", 780, 24, 120), *PINE), y=70, z=bz))

    # 6 oak gingerbread hearts with pastel icing borders
    heart_pts = [
        (0, -65), (-55, -10), (-65, 35), (-35, 65), (0, 35),
        (35, 65), (65, 35), (55, -10),
    ]
    icing_mats = [RED_ICING, WHITE_ICING, GREEN_ICING]
    for i in range(6):
        hx = -280 + (i % 3) * 280
        hz = 340 + (i // 3) * 340
        cookie = s3d.extrude(f"lebkuchen_heart_{i}", s3d.poly(heart_pts), 24)
        cookie = s3d.at(cookie, rx=90, x=hx, y=50, z=hz)
        parts.append(s3d.material(cookie, *OAK))

        icing = s3d.extrude(f"heart_icing_{i}", s3d.poly(heart_pts), 10)
        icing = s3d.at(icing, rx=90, x=hx, y=26, z=hz)
        parts.append(s3d.material(icing, *icing_mats[i % 3]))

    return s3d.assembly("wf_euro_lebkuchen_heart_board", *parts)
