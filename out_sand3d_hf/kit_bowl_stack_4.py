"""kit_bowl_stack_4 — vertical shelf stack of 4 chunky cream cereal bowls."""
import sand3d as s3d

CREAM = ("ceramic", "#F2EFE8")


def _bowl(idx, z0):
    prof = s3d.poly([(0, 0), (38, 0), (52, 12), (78, 64), (80, 74),
                     (70, 74), (0, 20)])
    bowl = s3d.at(s3d.revolve(f"stack_bowl_{idx}_body", prof), z=z0)
    return s3d.material(bowl, *CREAM)


def build():
    parts = []
    with s3d.facets(8):
        for i, z0 in enumerate((0, 30, 60, 90)):
            parts.append(_bowl(i + 1, z0))
    return s3d.assembly("kit_bowl_stack_4", *parts)
