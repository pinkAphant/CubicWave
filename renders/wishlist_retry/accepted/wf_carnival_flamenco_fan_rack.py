"""640x280x480 mm wooden display rack of 5 fanned Spanish flamenco fans seated at z=0."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
RED = ("fabric", "#D62424")
BLACK = ("fabric", "#1B1D22")


def build():
    parts = []
    # Stepped walnut display stand seated at z=0
    base = s3d.at(s3d.material(s3d.box("rack_base", 640, 280, 24), *WALNUT), z=0)
    back_rail = s3d.at(s3d.material(s3d.box("rack_back_rail", 600, 24, 42), *WALNUT), y=110, z=200)
    parts.extend([base, back_rail])
    for sx in (-290, 290):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{sx}", 28, 28, 220), *WALNUT), x=sx, y=110, z=24))

    # 5 fanned Spanish flamenco fans (400 mm diameter)
    for i in range(5):
        ang = -32 + i * 16
        rad = math.radians(ang)
        fx = int(round(190 * math.sin(rad)))
        fy = -20 + i * 10
        fz = 24 + i * 4
        parts.append(s3d.at(s3d.material(s3d.box(f"fan_leaf_{i}", 280, 12, 280), *(RED if i % 2 == 0 else BLACK)), x=fx, y=fy, z=fz, ry=ang))

    return s3d.assembly("wf_carnival_flamenco_fan_rack", *parts)
