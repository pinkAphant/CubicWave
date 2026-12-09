"""Cantilevered offset patio sun umbrella with cross ballast base and 8-ribbed canopy."""
import math
import sand3d as s3d

STEEL = ("steel", "#282C32")
FABRIC = ("fabric", "#2452B8")
FABRIC_ALT = ("fabric", "#2E62D4")


def build():
    parts = []
    # Cross-shaped steel ballast base at z=0
    cross_x = s3d.at(s3d.material(s3d.box("ballast_cross_x", 1100, 220, 60), *STEEL), x=0, y=0, z=0)
    cross_y = s3d.at(s3d.material(s3d.box("ballast_cross_y", 220, 1100, 60), *STEEL), x=0, y=0, z=0)
    hub = s3d.at(s3d.material(s3d.box("ballast_hub", 320, 320, 120), *STEEL), x=0, y=0, z=0)
    parts.extend([cross_x, cross_y, hub])

    # Curved mast arm rising from hub and cantilevering outward
    with s3d.facets(8):
        mast = s3d.at(s3d.material(s3d.cylinder("cantilever_mast", 76, 2250), *STEEL), x=0, y=0, z=120)
        boom = s3d.at(s3d.material(s3d.cylinder("cantilever_boom", 56, 1150), *STEEL), x=0, y=0, z=2320, rx=90)
        parts.extend([mast, boom])

    # Suspended 8-ribbed navy canopy centered at x=1000, y=550, z=2050..2450
    cx, cy = 1000, 550
    with s3d.facets(8):
        canopy = s3d.at(s3d.material(s3d.cone("umbrella_canopy", 2200, 340, d2=140), *FABRIC), x=cx, y=cy, z=2050)
        vent = s3d.at(s3d.material(s3d.cylinder("top_wind_vent", 160, 60), *FABRIC_ALT), x=cx, y=cy, z=2390)
        parts.extend([canopy, vent])

    for i in range(8):
        deg = i * 45
        rad = math.radians(deg)
        rx = -72 * math.sin(rad)
        ry = 72 * math.cos(rad)
        rib = s3d.at(
            s3d.material(s3d.box(f"canopy_rib_{i}", 18, 18, 320), *STEEL),
            x=cx + 1020 * math.cos(rad),
            y=cy + 1020 * math.sin(rad),
            z=2060,
            rx=rx,
            ry=ry,
        )
        parts.append(rib)

    return s3d.assembly("sd_beach_umbrella_cantilever_offset_patio", *parts)
