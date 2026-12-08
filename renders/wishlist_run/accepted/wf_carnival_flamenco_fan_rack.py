"""Wooden display rack of 5 fanned Spanish flamenco fans."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
RED = ("fabric", "#D62424")
BLACK = ("fabric", "#1B1D22")

WIDTH = 640
DEPTH = 280
HEIGHT = 480


def build():
    parts = []
    # Stepped walnut display stand seated at z=0
    base = s3d.at(s3d.material(s3d.box("stand_base", WIDTH, DEPTH, 24), *WALNUT), z=0)
    step_1 = s3d.at(s3d.material(s3d.box("stand_step_1", 560, 200, 24), *WALNUT), y=20, z=24)
    parts.extend([base, step_1])

    # 5 fanned flamenco fans seated on the stand
    with s3d.facets(8):
        for i in range(5):
            fx = -220 + i * 110
            # Fan handle + pivot pin
            handle = s3d.at(
                s3d.material(s3d.box(f"fan_handle_{i}", 16, 16, 110), *WALNUT),
                x=fx,
                y=-20,
                z=48,
            )
            # Pleated fan leaf (half-disc)
            leaf = s3d.at(
                s3d.material(s3d.cylinder(f"fan_leaf_{i}", 220, 14), *(RED if i % 2 == 0 else BLACK)),
                x=fx,
                y=-10,
                z=140,
                rx=90,
            )
            parts.extend([handle, leaf])

    return s3d.assembly("wf_carnival_flamenco_fan_rack", *parts)
