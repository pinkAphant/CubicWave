"""kit_cutting_board_oak — butcher-block board, alternating strips, juice channel."""
import sand3d as s3d

OAK = ("oak", "#B3834E")
WALNUT = ("walnut", "#6B4628")
DARK = ("walnut", "#7A5230")
Y_CENTERS = (-104, -52, 52, 104)


def build():
    parts = []
    # centre strip is split around the handle cutout slot
    halves = [(-190, -170), (-70, 190)]
    strips = [(-104, "full"), (-52, "full"), (0, halves[0]), (0, halves[1]),
              (52, "full"), (104, "full")]
    for i, (yc, span) in enumerate(strips):
        mat = OAK if i % 2 == 0 else WALNUT
        if span == "full":
            strip = s3d.at(s3d.box(f"endgrain_strip_{i}", 380, 52, 28),
                           y=yc, z=0)
        else:
            a, b = span
            strip = s3d.at(s3d.box(f"endgrain_strip_{i}_slot", b - a, 52, 28),
                           x=(a + b) / 2, y=yc, z=0)
        parts.append(s3d.material(strip, *mat))
    # perimeter juice-channel bead frame, seated 1 mm proud of the top face
    chan = [s3d.at(s3d.box("juice_chan_back", 344, 12, 10), y=98, z=19),
            s3d.at(s3d.box("juice_chan_front", 344, 12, 10), y=-98, z=19),
            s3d.at(s3d.box("juice_chan_right", 12, 208, 10), x=182, z=19),
            s3d.at(s3d.box("juice_chan_left", 12, 208, 10), x=-182, z=19)]
    parts += [s3d.material(c, *DARK) for c in chan]
    return s3d.assembly("kit_cutting_board_oak", *parts)
