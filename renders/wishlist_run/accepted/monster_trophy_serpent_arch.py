"""monster_trophy_serpent_arch — Sea Serpent Ribcage Arch 1480x620x1650 mm.

Coastal `rock` (#686e74) plinth with a `sand` (#d4c29a) beach mound; seven curved
`plastic` (#dcd6c4) colossal rib bones (s3d.facets(8)) rise from the mound and arc
overhead into a soaring skeletal arch crowned by a skull finial.
"""
import sand3d as s3d

ROCK = ("rock", "#686E74")
SAND = ("sand", "#D4C29A")
BONE = ("plastic", "#DCD6C4")

PLINTH_H = 160
MOUND_H = 120


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.box("coastal_plinth", 1480, 620, PLINTH_H), *ROCK), z=0)
        parts.append(plinth)
        mound = s3d.at(s3d.material(s3d.dome("sand_mound", 1200, MOUND_H), *SAND), z=PLINTH_H)
        parts.append(mound)

        # seven colossal rib bones: y in [-520, +520], each a curved bone arc
        for i in range(7):
            t = i / 6.0
            y = -520 + 1040 * t
            # rib rises from the mound and arcs over toward the crown
            pts = [
                (0, y, PLINTH_H + MOUND_H - 20),
                (0, y, 700 + 120 * (1 - abs(2 * t - 1))),
                (0, y * 0.75, 1150 + 150 * (1 - abs(2 * t - 1))),
                (0, y * 0.35, 1420 + 120 * (1 - abs(2 * t - 1))),
                (0, 0, 1560),
            ]
            rib = s3d.wire(f"rib_bone_{i}", pts, 44)
            parts.append(s3d.material(rib, *BONE))

        # skull finial crowning the arch
        skull = s3d.at(s3d.material(s3d.sphere("skull_finial", 180), *BONE), y=0, z=1470)
        parts.append(skull)
        jaw = s3d.at(s3d.material(s3d.box("skull_jaw", 120, 220, 60), *BONE), y=0, z=1430)
        parts.append(jaw)
    return s3d.assembly("monster_trophy_serpent_arch", *parts)
