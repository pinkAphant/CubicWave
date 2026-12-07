"""ss_ladder — 3 m station ladder, 600 x 100 x 3000 mm.

Two steel rails (60x100x3000 at x=+-270) joined into one part, so the piece
carries ONE box collider over the whole frame; ten orange rungs (480x100x40,
z centres 150..2850 step 300) joined into the collider-free `rungs` part.
"""
import sand3d as s3d

STEEL = ("steel", "#a8abb0")
ORANGE = ("painted_metal", "#D85A2A")

PIECE_META = {"no_collider": ["rungs"]}


def build():
    rails = s3d.material(
        s3d.at(s3d.box("ladder_rails", 60, 100, 3000), x=270), *STEEL)
    rails = s3d.join(rails, s3d.material(
        s3d.at(s3d.box("rail_left", 60, 100, 3000), x=-270), *STEEL))

    rungs = None
    for k in range(10):
        rung = s3d.material(
            s3d.at(s3d.box("rungs" if rungs is None else f"rung_{k}", 480, 100, 40),
                   z=130 + 300 * k), *ORANGE)
        rungs = rung if rungs is None else s3d.join(rungs, rung)

    return s3d.assembly("ss_ladder", rails, rungs)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_ladder_3m.glb")
