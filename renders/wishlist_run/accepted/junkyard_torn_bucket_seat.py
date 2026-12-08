"""Weathered torn car bucket seat with exposed foam and rusted floor rails."""
import sand3d as s3d

LEATHER = ("leather", "#6E5844")
FOAM = ("foam", "#D8B858")
STEEL = ("steel", "#4C423A")

WIDTH = 560
DEPTH = 620
HEIGHT = 780


def build():
    parts = []
    # Rusted steel floor rails at z=0..24
    for side, rx in [("left", -220), ("right", 220)]:
        rail = s3d.at(
            s3d.material(s3d.box(f"floor_rail_{side}", 36, DEPTH - 40, 24), *STEEL),
            x=rx,
            z=0,
        )
        parts.append(rail)

    # Seat base pan + crooked leather cushion + exposed yellow foam patch
    base_pan = s3d.at(
        s3d.material(s3d.box("seat_base_pan", WIDTH - 40, DEPTH - 60, 40), *STEEL),
        z=24,
    )
    cushion = s3d.at(
        s3d.material(s3d.box("leather_seat_cushion", WIDTH - 60, DEPTH - 80, 110), *LEATHER),
        z=64,
    )
    foam_patch = s3d.at(
        s3d.material(s3d.box("exposed_foam_padding", 180, 220, 40), *FOAM),
        x=110,
        y=-60,
        z=164,
    )
    parts.extend([base_pan, cushion, foam_patch])

    # Backrest frame + leather backrest + torn top edge
    back_frame = s3d.at(
        s3d.material(s3d.box("backrest_steel_frame", WIDTH - 80, 40, HEIGHT - 174), *STEEL),
        y=DEPTH // 2 - 60,
        z=174,
    )
    backrest = s3d.at(
        s3d.material(s3d.box("leather_backrest", WIDTH - 100, 120, HEIGHT - 210), *LEATHER),
        y=DEPTH // 2 - 100,
        z=190,
    )
    torn_top = s3d.at(
        s3d.material(s3d.box("torn_backrest_foam", 160, 60, 60), *FOAM),
        x=-120,
        y=DEPTH // 2 - 100,
        z=HEIGHT - 60,
    )
    parts.extend([back_frame, backrest, torn_top])

    return s3d.assembly("junkyard_torn_bucket_seat", *parts)
