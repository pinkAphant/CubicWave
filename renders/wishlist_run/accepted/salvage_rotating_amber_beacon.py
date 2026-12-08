"""Tow-truck roof-mount rotating amber strobe beacon with chrome skirt and ribbed dome."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
AMBER = ("glass", "#FFAA22")
GLOW = ("light", "#FFBB33")

WIDTH = 195
DEPTH = 195
HEIGHT = 245


def build():
    parts = []
    with s3d.facets(18):
        # Flanged chrome skirt base (z=0..36)
        flange = s3d.at(s3d.material(s3d.cylinder("beacon_flange", 195, 18), *CHROME), z=0)
        skirt = s3d.at(s3d.material(s3d.cylinder("beacon_skirt", 168, 18), *CHROME), z=18)
        parts.extend([flange, skirt])

        # Translucent amber dome (z=36..215)
        dome = s3d.at(s3d.material(s3d.cylinder("amber_dome", 152, 179), *AMBER), z=36)
        parts.append(dome)

        # Internal glowing parabolic reflector (z=36..160)
        reflector = s3d.at(s3d.material(s3d.cone("parabolic_reflector", 118, 124, d2=42), *GLOW), z=36)
        parts.append(reflector)

        # 6 vertical chrome ribs around dome (z=36..215)
        for i in range(6):
            rib = s3d.at(
                s3d.material(s3d.box(f"dome_rib_{i}", 12, 12, 179), *CHROME),
                x=76,
                z=36,
                rz=i * 60,
            )
            parts.append(rib)

        # Chrome top cap (z=215..245)
        cap = s3d.at(s3d.material(s3d.cone("beacon_cap", 172, 30, d2=110), *CHROME), z=215)
        parts.append(cap)

    return s3d.assembly("salvage_rotating_amber_beacon", *parts)
