"""Stylized low-poly circus tent ring-curb segment with rubber top tread."""
import math
import sand3d as s3d

RED = ("painted_metal", "#D83228")
CREAM = ("painted_metal", "#F2EDE2")
RUBBER = ("rubber", "#1E2022")

WIDTH = 2200
DEPTH = 420
HEIGHT = 480


def build():
    parts = []
    # Curved 30-degree ring-curb segment built from 6 alternating red/cream blocks
    for i in range(6):
        deg = -12.5 + i * 5
        rad = math.radians(deg)
        cx = round(1200 * math.sin(rad))
        cy = round(1200 * math.cos(rad))
        mat = RED if i % 2 == 0 else CREAM
        block = s3d.at(
            s3d.material(s3d.box(f"curb_block_{i}", 120, 420, 440), *mat),
            x=cx,
            y=cy,
            z=0,
            rz=-deg,
        )
        parts.append(block)

    # Rubber top tread arc seated at z=440..480
    with s3d.facets(12):
        tread = s3d.at(
            s3d.material(s3d.tube("curb_tread", 2400, 2160, 40), *RUBBER),
            z=440,
        )
        parts.append(tread)

    return s3d.assembly("ev_circus_tent_rig_ringmaster_curb_arc", *parts)
