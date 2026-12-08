"""Neon-accented club vape pen with glowing collar ring, glass tank, and chrome drip tip."""
import sand3d as s3d

BODY = ("painted_metal", "#222630")
NEON = ("light", "#ff44cc")
GLASS = ("glass", "#d4eef4")
CHROME = ("chrome", "#bcc4cc")

DIAMETER = 21


def build():
    parts = []
    with s3d.facets(12):
        # Lower battery tube (z=0..68)
        parts.append(s3d.at(s3d.material(s3d.cylinder("battery_tube", DIAMETER, 68), *BODY), z=0))
        # Glowing neon collar ring (z=68..78)
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_collar_ring", DIAMETER, 10), *NEON), z=68))
        # Clear glass tank (z=78..108)
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tank", DIAMETER, 30), *GLASS), z=78))
        # Chrome drip tip (z=108..128)
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_drip_tip", 14, 20), *CHROME), z=108))
    return s3d.assembly("vape_pen_led_ring", *parts)
