"""Glowing neon clinking champagne flutes sign seated at z=0 (440x40x320 mm)."""
import sand3d as s3d

GLASS = ("glass", "#181A1E")
YELLOW = ("light", "#FFE45E")
PINK = ("light", "#EC4899")


def build():
    parts = []
    # Acrylic backplate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("backplate", 440, 16, 320), *GLASS), z=0))
    # Twin tilted flute outlines: stems, bowls, and clinking contact
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flute_stem_{sx}", 12, 110), *YELLOW), x=sx * 90, y=-14, z=40, ry=sx * 12))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flute_foot_{sx}", 70, 12), *YELLOW), x=sx * 78, y=-14, z=28, ry=sx * 12))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flute_bowl_{sx}", 30, 130, d2=80), *YELLOW), x=sx * 100, y=-14, z=140, ry=sx * 12))
        # Clinking starburst bubbles at the contact point
        parts.append(s3d.at(s3d.material(s3d.sphere("clink_burst", 44), *PINK), y=-14, z=268))
        for i, (bx, bz) in enumerate(((-60, 250), (60, 250), (-45, 290), (45, 290))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"star_bubble_{i}", 20), *PINK), x=bx, y=-14, z=bz))
    return s3d.assembly("party_neon_cheers_cocktail", *parts)
