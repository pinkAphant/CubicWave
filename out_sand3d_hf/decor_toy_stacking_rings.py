"""Classic nursery rainbow ring-stacker toy."""
import sand3d as s3d

BIRCH = ("birch", "#DFBE8E")
PURPLE = ("glossy_plastic", "#7E48A8")
COBALT = ("glossy_plastic", "#2A5BB8")
EMERALD = ("glossy_plastic", "#2C8F56")
YELLOW = ("glossy_plastic", "#F2C738")
ORANGE = ("glossy_plastic", "#EE7228")
RED = ("glossy_plastic", "#D4332C")


def build():
    with s3d.facets(12):
        base_disc = s3d.at(
            s3d.material(s3d.cylinder("rocking_base", 138, 28), *BIRCH),
            z=0,
        )
        spindle = s3d.at(
            s3d.material(s3d.cone("center_spindle", 38, 178, d2=26), *BIRCH),
            z=24,
        )
        # 5 graduated rings (>=22 mm thick) using tube to stay well under tri_budget
        rings_spec = [
            ("ring_purple", 130, 42, 28, PURPLE, 28),
            ("ring_cobalt", 116, 40, 26, COBALT, 56),
            ("ring_emerald", 102, 38, 26, EMERALD, 82),
            ("ring_yellow", 90, 36, 24, YELLOW, 108),
            ("ring_orange", 76, 34, 24, ORANGE, 132),
        ]
    rings = []
    with s3d.facets(6):
        for name, d_out, d_in, h, mat, z_pos in rings_spec:
            ring = s3d.at(
                s3d.material(s3d.tube(name, d_out, d_in, h), *mat),
                z=z_pos,
            )
            rings.append(ring)

        finial = s3d.at(
            s3d.material(s3d.sphere("red_finial", 42), *RED),
            z=182,
        )

    return s3d.assembly("decor_toy_stacking_rings", base_disc, spindle, *rings, finial)
