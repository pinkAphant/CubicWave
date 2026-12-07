"""kit_bowl_ramen — indigo/red ramen bowl with amber broth and birch chopsticks."""
import sand3d as s3d

INDIGO = ("ceramic", "#22262D")
RED = ("ceramic", "#C9382B")
BROTH = ("water", "#D4923A")
BIRCH = ("birch", "#D8B584")


def build():
    parts = []
    with s3d.facets(16):
        body = s3d.at(s3d.cone("ramen_bowl_body", 120, 92, d2=200), z=0)
        cavity = s3d.at(s3d.cone("bowl_cavity_tool", 96, 80, d2=176), z=12)
        body = s3d.cut(body, cavity)
        parts.append(s3d.material(body, *INDIGO))
        liner = s3d.at(s3d.cone("red_interior_liner", 93, 78, d2=173), z=13)
        parts.append(s3d.material(liner, *RED))
        broth = s3d.at(s3d.cylinder("amber_broth_surface", 172, 10), z=64)
        parts.append(s3d.material(broth, *BROTH))
        for sy in (-22, 22):
            stick = s3d.at(s3d.box(f"birch_chopstick_{sy}", 220, 10, 12),
                           y=sy, z=92)
            parts.append(s3d.material(stick, *BIRCH))
    return s3d.assembly("kit_bowl_ramen", *parts)
