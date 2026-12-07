"""ss_vent_grille — 1000 x 200 x 1000 duct housing with recessed intake louvers.

Chalk housing 1000 x 200 x 1000 (z in [0, 1000]) with an 800 x 600 through
intake cut centered in the front (-Y) face (tool 800 x 204 x 600, 2 mm
overshoot past both faces). Five slate 880 x 28 x 88 slats span the opening,
their front faces stepping 30/22 mm behind the face plane (recessed
shadow-gap idiom), joined, no collider. A crimson 60 x 24 x 120 latch sits
2 mm recessed in a pocket cut into the front face's top-right corner — above
the intake, because the 880-wide slats run 40 mm into each jamb and block a
mid-height pocket. Housing + latch keep box colliders; envelope exactly
[1000, 200, 1000].
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
CRIMSON = ("painted_metal", "#B81D24")

PIECE_META = {"no_collider": ["vent_louvers"]}


def build():
    vent_housing = s3d.material(
        s3d.at(s3d.box("vent_housing", 1000, 200, 1000), z=0),
        *CHALK, roughness=0.9,
    )
    vent_housing = s3d.cut(
        vent_housing,
        s3d.at(s3d.box("intake_cut", 800, 204, 600), z=200),
        s3d.at(s3d.box("latch_pocket", 64, 32, 126), x=460, y=-86, z=827),
    )

    vent_louvers = None
    for k in range(5):
        front = -70 if k % 2 == 0 else -78        # 30 / 22 mm behind the -Y face
        slat = s3d.material(
            s3d.at(s3d.box("vent_louvers" if vent_louvers is None else f"vent_slat_{k + 1}",
                           880, 28, 88),
                   y=front + 14, z=216 + 120 * k),
            *SLATE,
        )
        vent_louvers = slat if vent_louvers is None else s3d.join(vent_louvers, slat)

    vent_latch = s3d.material(
        s3d.at(s3d.box("vent_latch", 60, 24, 120), x=460, y=-86, z=830),
        *CRIMSON,
    )

    return s3d.assembly("ss_vent_grille", vent_housing, vent_louvers, vent_latch)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_vent_grille_1x1.glb")
