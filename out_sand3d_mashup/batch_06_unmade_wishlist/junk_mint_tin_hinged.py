"""Brushed-metal hinged pocket mint tin with embossed lid and mints (95x60x22 mm)."""
import sand3d as s3d

TIN = ("brushed_steel", "#C8D0D8")
STRIPE = ("painted_metal", "#1F6B38")
MINT = ("snow", "#F8FAF8")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("tin_base", 94, 58, 16), *TIN), 3),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("tin_lid", 96, 60, 6), *TIN), 2), z=16),
        s3d.at(s3d.material(s3d.box("tin_band", 72, 36, 2), *STRIPE), z=22),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("loose_mint_1", 12, 5), *MINT), x=-62, y=-12, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("loose_mint_2", 12, 5), *MINT), x=-58, y=10, z=0))
    return s3d.assembly("junk_mint_tin_hinged", *parts)
