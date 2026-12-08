"""Five-ball Newton's cradle kinetic desk sculpture."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
CHROME = ("chrome", "#D8DEE6")
STEEL = ("chrome", "#E8EDF2")


def build():
    parts = []
    # Walnut base (180 x 140 x 16 at z=0)
    base = s3d.at(s3d.material(s3d.box("walnut_base", 180, 140, 16), *WALNUT), z=0)
    parts.append(base)

    # Twin chrome U-frames at x=+-82 (z=16..175)
    for side, fx in [("left", -82), ("right", 82)]:
        post_f = s3d.at(s3d.material(s3d.box(f"frame_post_f_{side}", 12, 12, 159), *CHROME), x=fx, y=-52, z=16)
        post_b = s3d.at(s3d.material(s3d.box(f"frame_post_b_{side}", 12, 12, 159), *CHROME), x=fx, y=52, z=16)
        top_bar = s3d.at(s3d.material(s3d.box(f"frame_top_{side}", 12, 116, 12), *CHROME), x=fx, y=0, z=163)
        parts.extend([post_f, post_b, top_bar])

    # 5 suspended chrome steel spheres (d=28, z=60..88)
    with s3d.facets(8):
        for i in range(5):
            bx = -56 + i * 28
            wire_f = s3d.at(s3d.material(s3d.box(f"susp_wire_f_{i}", 4, 4, 77), *CHROME), x=bx, y=-52, z=86)
            wire_b = s3d.at(s3d.material(s3d.box(f"susp_wire_b_{i}", 4, 4, 77), *CHROME), x=bx, y=52, z=86)
            ball = s3d.at(s3d.material(s3d.sphere(f"steel_ball_{i}", 28), *STEEL), x=bx, y=0, z=60)
            parts.extend([wire_f, wire_b, ball])

    return s3d.assembly("hobby_newtons_cradle_5ball", *parts)
