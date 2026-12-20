"""420x420x460 mm stylized low-poly trophy case (acrylic ball cube) seated at z=0: stepped walnut trophy base holding a leather faceted basketball inside a clear glass cube."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
LEATHER = ("leather", "#A85428")
GLASS = ("glass", "#B8DCE8")

W, D, H = 420, 420, 460


def build():
    parts = []
    # stepped walnut trophy base (420 x 420 x 120)
    parts.append(s3d.material(s3d.box("base_step_1", 420, 420, 60), *WALNUT))
    parts.append(s3d.at(s3d.material(s3d.box("base_step_2", 340, 340, 60), *WALNUT), z=60))

    # faceted leather basketball (d=240) resting on the base top
    with s3d.facets(12):
        ball = s3d.material(s3d.sphere("leather_ball", 240), *LEATHER)
    parts.append(s3d.at(ball, z=120))

    # clear glass cube enclosure (420 x 420 x 340)
    cube = s3d.material(s3d.box("glass_cube", 420, 420, 340), *GLASS)
    cube = s3d.shell(cube, 12, open="+Z")
    parts.append(s3d.at(cube, z=120))

    return s3d.assembly("ev_trophy_case_acrylic_ball_cube", *parts)
