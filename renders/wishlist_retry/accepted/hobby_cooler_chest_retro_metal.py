"""Retro belted-steel ice chest cooler with side bottle opener."""
import sand3d as s3d

RED = ("painted_metal", "#D42626")
WHITE = ("plastic", "#F4F4F0")
CHROME = ("chrome", "#DCE2E8")

WIDTH = 560
DEPTH = 360
HEIGHT = 420


def build():
    parts = []
    # Hollowed painted_metal body (560 x 360 x 320 at z=0)
    body_outer = s3d.at(
        s3d.material(s3d.box("cooler_body_outer", WIDTH, DEPTH, 320), *RED),
        z=0,
    )
    body_cav = s3d.at(
        s3d.box("cooler_body_cav", WIDTH - 36, DEPTH - 36, 290),
        z=30,
    )
    body = s3d.cut(body_outer, body_cav)
    parts.append(body)

    # White plastic hinged lid (z=320..420)
    lid = s3d.at(
        s3d.material(s3d.box("cooler_lid", WIDTH, DEPTH, 100), *WHITE),
        z=320,
    )
    parts.append(lid)

    # Chrome front latch
    latch = s3d.at(
        s3d.material(s3d.box("cooler_latch", 48, 20, 68), *CHROME),
        y=-(DEPTH // 2 + 10),
        z=270,
    )
    parts.append(latch)

    # Side handles protruding 20 mm on -X/+X (total X = 600 mm)
    for side, sx in [("left", -(WIDTH // 2 + 10)), ("right", WIDTH // 2 + 10)]:
        handle = s3d.at(
            s3d.material(s3d.box(f"cooler_handle_{side}", 20, 140, 24), *CHROME),
            x=sx,
            z=220,
        )
        parts.append(handle)

    return s3d.assembly("hobby_cooler_chest_retro_metal", *parts)
