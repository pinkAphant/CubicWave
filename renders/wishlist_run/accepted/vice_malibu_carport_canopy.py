"""Vice City C12 club_malibu carport canopy seated at z=0: midnight navy and hot pink cantilevered retro carport with angled steel posts."""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2440")
PINK = ("painted_metal", "#FF4D8D")
STEEL = ("steel", "#23282D")
CHROME = ("chrome", "#D8E0E6")


def build():
    parts = []
    # Two angled steel posts at rear corners (y=+960)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 90, 90, 2260), *STEEL),
                            x=sx * 820, y=960, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_foot_{sx}", 200, 200, 20), *CHROME),
                            x=sx * 820, y=960, z=0))
    # Rear cross beam
    parts.append(s3d.at(s3d.material(s3d.box("rear_beam", 1720, 90, 90), *STEEL),
                        y=960, z=2170))
    # Cantilevered canopy roof: navy deck + hot pink fascia band
    parts.append(s3d.at(s3d.material(s3d.box("canopy_deck", 1800, 2200, 60), *NAVY),
                        z=2340))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_fascia", 1800, 2200, 100), *PINK),
                        z=2240))
    # Twin pink edge beams under the canopy front
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"edge_beam_{sx}", 60, 2200, 60), *PINK),
                            x=sx * 870, z=2180))
    return s3d.assembly("vice_malibu_carport_canopy", *parts)
