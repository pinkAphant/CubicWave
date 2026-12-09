"""Open Gothic cobweb archway with twin lattice columns and dangling spider."""
import sand3d as s3d

STEEL = ("steel", "#1D2024")
WEB = ("painted_metal", "#383D44")
SPIDER = ("plastic", "#242428")

WIDTH = 1900
DEPTH = 200
HEIGHT = 2250


def build():
    parts = []
    # Twin lattice side columns (240 mm wide, z=0..1250)
    for side, cx in [("left", -830), ("right", 830)]:
        for sx in (-100, 100):
            parts.append(s3d.at(s3d.material(s3d.box(f"col_{side}_post_{sx}", 40, DEPTH, 1250), *STEEL), x=cx + sx, z=0))
        for rz in (220, 520, 820, 1120):
            parts.append(s3d.at(s3d.material(s3d.box(f"col_{side}_rung_{rz}", 240, 60, 36), *STEEL), x=cx, z=rz))

    # Pointed ogee arch frame (z=1250..2250)
    for sx in (-100, 100):
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_pier_{sx}", 40, DEPTH, 420), *STEEL), x=sx, z=1250))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crown", 240, DEPTH, 40), *STEEL), x=0, z=2210))

    # Radial spiderweb struts across the arch opening
    with s3d.facets(6):
        for i, ang in enumerate((25, 55, 90, 125, 155)):
            import math
            rad = math.radians(ang)
            sx = round(620 * math.cos(rad))
            sz = 1280 + round(620 * math.sin(rad))
            parts.append(s3d.at(s3d.material(s3d.box(f"web_strut_{i}", 24, 24, 640), *WEB), x=sx, z=sz, ry=ang - 90))
        # Central dangling faceted spider
        parts.append(s3d.at(s3d.material(s3d.sphere("spider_body", 110), *SPIDER), x=0, z=1560))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spider_thread", 12, 620), *WEB), x=0, z=1660))

    return s3d.assembly("sd_haunted_gate_cobweb_trellis_portal", *parts)
