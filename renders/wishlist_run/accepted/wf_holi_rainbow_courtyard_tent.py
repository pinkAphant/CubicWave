"""Open-sided rainbow fabric Holi courtyard canopy with four pine poles."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
MAGENTA = ("fabric", "#E0287A")
YELLOW = ("fabric", "#F5C518")
CYAN = ("fabric", "#00B4D8")

W, D, H = 2800, 2800, 2650


def build():
    parts = []
    for i, (x, y) in enumerate(((-1320, -1320), (1320, -1320), (-1320, 1320), (1320, 1320))):
        parts.append(s3d.at(s3d.material(s3d.box(f"corner_pole_{i}", 80, 80, H), *PINE), x=x, y=y, z=0))

    # Four draped triangular ceiling sails meeting at the center apex
    sails = [
        ([(-1320, -1320, 2570), (1320, -1320, 2570), (0, 0, 2650)], MAGENTA),
        ([(-1320, 1320, 2570), (1320, 1320, 2570), (0, 0, 2650)], CYAN),
        ([(-1320, -1320, 2570), (-1320, 1320, 2570), (0, 0, 2650)], YELLOW),
        ([(1320, -1320, 2570), (1320, 1320, 2570), (0, 0, 2650)], MAGENTA),
    ]
    for i, (pts, mat) in enumerate(sails):
        sail = s3d.material(s3d.wire(f"ceiling_sail_{i}", pts + [pts[0]], 20), *mat)
        parts.append(sail)

    return s3d.assembly("wf_holi_rainbow_courtyard_tent", *parts)
