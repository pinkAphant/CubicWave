"""Compact studio upright piano with matching padded bench."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2E1B")
WHITE_KEY = ("plastic", "#F6F6F2")
BLACK_KEY = ("plastic", "#1A1C20")
BRASS = ("brass", "#E0B43E")
BENCH_LEATHER = ("leather", "#23262C")

PIANO_W = 1480
PIANO_D = 620
PIANO_H = 1180


def build():
    parts = []
    # Piano lower cabinet (z=0..720)
    lower_cab = s3d.at(
        s3d.material(s3d.box("piano_lower_cabinet", PIANO_W, PIANO_D, 720), *WALNUT),
        z=0,
    )
    parts.append(lower_cab)

    # Piano upper cabinet (z=720..1180)
    upper_cab = s3d.at(
        s3d.material(s3d.box("piano_upper_cabinet", PIANO_W, 280, 460), *WALNUT),
        y=170,
        z=720,
    )
    parts.append(upper_cab)

    # Keyboard shelf (z=680..720)
    key_shelf = s3d.at(
        s3d.material(s3d.box("keyboard_shelf", PIANO_W, 220, 40), *WALNUT),
        y=-200,
        z=680,
    )
    parts.append(key_shelf)

    # 88 piano keys (24 white + 16 black)
    for i in range(24):
        kx = -690 + i * 60
        w_key = s3d.at(
            s3d.material(s3d.box(f"white_key_{i}", 56, 140, 20), *WHITE_KEY),
            x=kx,
            y=-240,
            z=720,
        )
        parts.append(w_key)

    black_offsets = [0, 1, 3, 4, 5, 7, 8, 10, 11, 12, 14, 15, 17, 18, 20, 21]
    for idx, i in enumerate(black_offsets):
        kx = -690 + i * 60 + 28
        b_key = s3d.at(
            s3d.material(s3d.box(f"black_key_{idx}", 30, 84, 14), *BLACK_KEY),
            x=kx,
            y=-208,
            z=740,
        )
        parts.append(b_key)

    # Brass 3-pedal lyre
    lyre = s3d.at(
        s3d.material(s3d.box("brass_pedal_lyre", 140, 40, 120), *BRASS),
        y=-290,
        z=120,
    )
    parts.append(lyre)

    # Matching padded leather bench (z=0..480)
    bench_seat = s3d.at(
        s3d.material(s3d.box("piano_bench_seat", 680, 320, 60), *BENCH_LEATHER),
        y=-520,
        z=420,
    )
    parts.append(bench_seat)

    for bx in (-280, 280):
        for by in (-620, -420):
            leg = s3d.at(
                s3d.material(s3d.box(f"bench_leg_{bx}_{by}", 44, 44, 420), *WALNUT),
                x=bx,
                y=by,
                z=0,
            )
            parts.append(leg)

    return s3d.assembly("hobby_upright_piano_compact", *parts)
