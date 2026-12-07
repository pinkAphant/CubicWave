"""Royal nutcracker king with velvet cape, scepter, and spiked gold crown (135x120x420 mm)."""
import sand3d as s3d

BLUE = ("painted_metal", "#1F4B8E")
GOLD = ("brass", "#E5B83B")
RED = ("velvet", "#A81C24")
SKIN = ("birch", "#F0C8A0")
WHITE = ("snow", "#F4F4F0")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("king_plinth", 120, 110, 28), *GOLD), 3),
        s3d.at(s3d.material(s3d.box("king_boots", 72, 44, 96), *BLUE), z=28),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("king_tunic", 86, 62, 115), *BLUE), 6), z=124),
        s3d.at(s3d.material(s3d.box("royal_cape", 98, 22, 185), *RED), y=34, z=55),
        s3d.at(s3d.material(s3d.box("king_head", 66, 60, 68), *SKIN), z=239),
        s3d.at(s3d.material(s3d.box("king_beard", 48, 18, 52), *WHITE), y=-28, z=220),
        s3d.at(s3d.material(s3d.box("scepter_rod", 12, 12, 240), *GOLD), x=62, y=-12, z=28),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_band", 74, 34), *GOLD), z=307))
        for i, (cx, cy) in enumerate(((-24, -18), (0, -26), (24, -18), (-20, 20), (20, 20))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"crown_spike_{i}", 18, 42, 0), *GOLD), x=cx, y=cy, z=341))
        parts.append(s3d.at(s3d.material(s3d.sphere("scepter_orb", 28), *GOLD), x=62, y=-12, z=266))
    return s3d.assembly("xmas_nutcracker_king", *parts)
