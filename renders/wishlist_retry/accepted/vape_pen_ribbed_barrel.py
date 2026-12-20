"""Fluted brass ribbed barrel vape pen seated at z=0 with alternating rubber grip rings, glass tank sleeve, and wide-bore tip."""
import sand3d as s3d

BRASS = ("brass", "#B8903C")
RUBBER = ("rubber", "#222529")
GLASS = ("glass", "#D6EDF4")


def build():
    parts = []
    with s3d.facets(8):
        # Lower battery barrel (z=0..48)
        parts.append(s3d.at(s3d.material(s3d.cylinder("battery_barrel", 20, 48), *BRASS), z=0))
        # Alternating rubber grip rings (z=10..20, z=28..38)
        parts.append(s3d.at(s3d.material(s3d.cylinder("grip_ring_1", 24, 10), *RUBBER), z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grip_ring_2", 24, 10), *RUBBER), z=28))
        # Glass tank sleeve (z=48..92)
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tank", 20, 44), *GLASS), z=48))
        # Wide-bore tip (z=92..120)
        parts.append(s3d.at(s3d.material(s3d.cone("wide_bore_tip", 20, 28, d2=14), *BRASS), z=92))
        # Mouthpiece cap (z=120..132)
        parts.append(s3d.at(s3d.material(s3d.cylinder("mouthpiece_cap", 14, 12), *RUBBER), z=120))
    return s3d.assembly("vape_pen_ribbed_barrel", *parts)
