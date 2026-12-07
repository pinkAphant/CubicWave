"""Horizontal steel fuel drum mounted on twin timber saddle cradles with spigot 1040x740x880 mm."""
import sand3d as s3d

DRUM = ("painted_metal", "#9C382B")
WOOD = ("oak", "#8E643C")
TAP = ("brass", "#C49C42")
BAND = ("steel", "#3E4348")


def build():
    parts = []
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_{sx}", 120, 680, 360), *WOOD), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_bar", 760, 90, 90), *WOOD), z=90))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("horiz_drum", 590, 920), *DRUM), x=-460, z=580, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("spigot", 140, 56, 56), *TAP), x=510, z=480))
    return s3d.assembly("barrel_horiz_saddle", *parts)
