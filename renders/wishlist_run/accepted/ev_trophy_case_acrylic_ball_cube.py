"""Stylized low-poly trophy case with a faceted basketball inside a clear cube."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
LEATHER = ("leather", "#A85428")
GLASS = ("glass", "#B8DCE8")

WIDTH = 420
DEPTH = 420
HEIGHT = 460


def build():
    parts = []
    # Stepped walnut trophy base (420 x 420 x 120 at z=0)
    step_1 = s3d.at(s3d.material(s3d.box("trophy_base_step_1", WIDTH, DEPTH, 60), *WALNUT), z=0)
    step_2 = s3d.at(s3d.material(s3d.box("trophy_base_step_2", 340, 340, 60), *WALNUT), z=60)
    parts.extend([step_1, step_2])

    # Faceted leather basketball (d=220, z=120..340)
    with s3d.facets(12):
        ball = s3d.at(s3d.material(s3d.sphere("leather_basketball", 220), *LEATHER), z=120)
        parts.append(ball)

    # Clear glass cube (420 x 420 x 340 at z=120..460)
    glass_outer = s3d.at(s3d.material(s3d.box("clear_glass_cube", WIDTH, DEPTH, 340), *GLASS), z=120)
    glass_cavity = s3d.at(s3d.box("glass_cavity", WIDTH - 24, DEPTH - 24, 340), z=120)
    glass_cube = s3d.cut(glass_outer, glass_cavity)
    parts.append(glass_cube)

    return s3d.assembly("ev_trophy_case_acrylic_ball_cube", *parts)
