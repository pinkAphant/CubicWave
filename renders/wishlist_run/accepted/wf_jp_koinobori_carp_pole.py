"""Children's Day koinobori carp streamer mast with 3 flying carp windsocks."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
BLACK = ("fabric", "#22252A")
RED = ("fabric", "#D62424")
BLUE = ("fabric", "#2868C4")
WHITE = ("fabric", "#F4F6F8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole_base", 240, 40), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole_lower", 48, 1500), *STEEL), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole_upper", 32, 1410), *STEEL), z=1540))

    # Spinning pinwheel at top (z=2950)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pinwheel_hub", 48, 40), *RED), z=2910))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"pinwheel_blade_{i}", 120, 12, 40), *BLUE), x=60, z=2910, rz=i * 90))

    # 3 flying carp windsocks (black, red, blue)
    for i, (mat, z_pos) in enumerate([(BLACK, 1200), (RED, 1750), (BLUE, 2250)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"carp_head_{i}", 140, 40, 140), *mat), x=70, z=z_pos))
        parts.append(s3d.at(s3d.material(s3d.box(f"carp_body_{i}", 420, 24, 110), *mat), x=350, z=z_pos + 15))
        parts.append(s3d.at(s3d.material(s3d.box(f"carp_tail_{i}", 120, 16, 160), *WHITE), x=620, z=z_pos - 25))

    return s3d.assembly("wf_jp_koinobori_carp_pole", *parts)
