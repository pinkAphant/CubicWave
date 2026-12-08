"""Giant Tanabata paper kusudama ball with five ruffled fukinagashi streamers."""
import math
import sand3d as s3d

PINK = ("fabric", "#e0287a")
GOLD = ("fabric", "#f2c14e")
TEAL = ("fabric", "#28a89c")
CORAL = ("fabric", "#f06a5a")
CREAM = ("fabric", "#f7f0e0")

TAIL_COLORS = [PINK, GOLD, TEAL, CORAL, CREAM]


def build():
    parts = []
    with s3d.facets(8):
        # Central hanging cord from z=1450 down to sphere top (z=1220)
        cord = s3d.at(
            s3d.material(s3d.cylinder("kusudama_hang_cord", 12, 230), *GOLD),
            z=1220,
        )
        parts.append(cord)

        # Pleated floral sphere (d=480, z=740..1220)
        sphere = s3d.at(
            s3d.material(s3d.sphere("kusudama_floral_sphere", 480), *PINK),
            z=740,
        )
        parts.append(sphere)

        # 6 petal crease ribs around equator
        for i in range(6):
            ang = i * 60
            rad = math.radians(ang)
            px = int(round(228 * math.cos(rad)))
            py = int(round(228 * math.sin(rad)))
            rib = s3d.at(
                s3d.material(s3d.box(f"kusudama_petal_rib_{i}", 24, 24, 220), *GOLD),
                x=px,
                y=py,
                z=870,
                rz=ang,
            )
            parts.append(rib)

    # 5 ruffled paper tails (950 mm long, z=0..950)
    for i, mat in enumerate(TAIL_COLORS):
        ang = i * 72
        rad = math.radians(ang)
        tx = int(round(140 * math.cos(rad)))
        ty = int(round(140 * math.sin(rad)))
        tail = s3d.at(
            s3d.material(s3d.box(f"kusudama_tail_{i}", 48, 48, 950), *mat),
            x=tx,
            y=ty,
            z=0,
        )
        parts.append(tail)

    return s3d.assembly("wf_jp_kusudama_streamer_ball", *parts)
