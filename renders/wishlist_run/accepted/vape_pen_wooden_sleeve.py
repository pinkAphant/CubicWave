"""Artisan walnut-sleeved vape pen with brass trim and glass chamber."""
import sand3d as s3d

WALNUT = ("walnut", "#68462C")
BRASS = ("brass", "#C0963E")
GLASS = ("glass", "#D6EEF4")
TIP = ("plastic", "#22252A")

DIAMETER = 24
HEIGHT = 126


def build():
    parts = []
    with s3d.facets(12):
        # Lower walnut battery sleeve (z=0..64)
        parts.append(s3d.at(s3d.material(s3d.cylinder("walnut_battery_sleeve", 24, 64), *WALNUT), z=0))
        # Brass trim ring 1 (z=64..72)
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_ring_lower", 24, 8), *BRASS), z=64))
        # Glass oil chamber (z=72..96)
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_oil_chamber", 20, 24), *GLASS), z=72))
        # Brass trim ring 2 (z=96..104)
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_ring_upper", 24, 8), *BRASS), z=96))
        # Upper walnut mouthpiece sleeve (z=104..116)
        parts.append(s3d.at(s3d.material(s3d.cylinder("walnut_mouthpiece_sleeve", 24, 12), *WALNUT), z=104))
        # Tapered plastic tip (z=116..126)
        parts.append(s3d.at(s3d.material(s3d.cone("plastic_tip", 20, 10, d2=12), *TIP), z=116))

    return s3d.assembly("vape_pen_wooden_sleeve", *parts)
