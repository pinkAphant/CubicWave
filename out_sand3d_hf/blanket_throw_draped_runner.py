"""blanket_throw_draped_runner — 1680x560x260 mm draped bed-foot throw blanket,
inverted U-bridge drape dropping 230 mm down both +/-X sides with stripes and fringe."""
import sand3d as s3d

W, D, H = 1680, 560, 260
FABRIC = ("fabric", "#C79246")
STRIPE = ("fabric", "#4A3828")

SPAN = 1540
TOP_Z0, TOP_Z1 = 226, 260
DROP = 230


def build():
    parts = []
    # 32mm-thick faceted top span z=226..260
    top = s3d.at(s3d.box("drape_top_span", SPAN, D, TOP_Z1 - TOP_Z0), z=TOP_Z0)
    parts.append(s3d.material(top, *FABRIC))

    for sx, tag in ((-1, "l"), (1, "r")):
        # hanging drop, 4 mm embedded into the top span
        drop = s3d.at(s3d.box(f"drape_drop_{tag}", 32, D, DROP), x=sx * 782, z=0)
        parts.append(s3d.material(drop, *FABRIC))
        # twin dark stripe accents (lower stripe also anchors the fringe)
        for j, z in enumerate((30, 90)):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"stripe_{tag}_{j}", 16, D - 40, 26),
                x=sx * 804, z=z), *STRIPE))
        # chunky woven fringe strips along the hanging bottom end
        for j in range(7):
            y = -252 + j * 84
            parts.append(s3d.material(s3d.at(
                s3d.box(f"fringe_{tag}_{j}", 30, 26, 60), x=sx * 825, y=y, z=0), *FABRIC))
    return s3d.assembly("blanket_throw_draped_runner", *parts)
