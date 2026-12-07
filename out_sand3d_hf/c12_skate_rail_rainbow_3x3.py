"""C12 3000x3000x1080 mm arched rainbow grind rail over low concrete speed-bump."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#D6D2C6")
ORANGE = ("painted_metal", "#E86E24")


def build():
    slab = s3d.at(s3d.material(s3d.box("concrete_slab", 3000, 3000, 200), *CONCRETE), z=0)
    bump = s3d.at(s3d.material(s3d.wedge("spine_bump_l", 420, 2960, 240), *CONCRETE), x=-210, z=200)
    bump_r = s3d.at(s3d.material(s3d.wedge("spine_bump_r", 420, 2960, 240), *CONCRETE), x=210, z=200, rz=180)
    parts = [slab, bump, bump_r]

    with s3d.facets(10):
        for i in range(9):
            t = (i - 4) / 4.0
            px = round(t * 1140)
            pz = round(1009 - 480 * (t * t))
            slope = -480 * 2 * t / 1140.0
            ry_deg = round(math.degrees(math.atan(-slope)))
            dia = 60 if (i % 2 == 0) else 54
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"rainbow_rail_seg_{i}", dia, 360), *ORANGE),
                    x=px - 170, z=pz, ry=90 + ry_deg,
                )
            )

        for i, lx in enumerate((-1140, -420, 420, 1140)):
            t = lx / 1140.0
            top_z = round(1009 - 480 * (t * t))
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"rail_leg_{i}", 46, top_z - 160), *ORANGE),
                    x=lx, z=180,
                )
            )

    return s3d.assembly("c12_skate_rail_rainbow_3x3", *parts)
