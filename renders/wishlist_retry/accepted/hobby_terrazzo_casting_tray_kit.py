"""Jesmonite terrazzo casting tray kit with silicone oval mold, mixing cup, and pigment jars."""
import sand3d as s3d

TRAY = ("concrete", "#E8E4DA")
MOLD = ("rubber", "#D8DEE6")
RED = ("glass", "#FF595E")
BLUE = ("glass", "#2A68C8")
YELW = ("glass", "#FFCA3A")
FLECK = ("rock", "#3A404A")


def build():
    parts = []
    # Cast terrazzo tray (260 x 180 x 28) with recessed cavity
    tray_outer = s3d.at(s3d.material(s3d.box("tray_outer", 260, 180, 28), *TRAY), z=0)
    tray_cut = s3d.at(s3d.box("tray_cut", 236, 156, 20), z=10)
    parts.append(s3d.cut(tray_outer, tray_cut))

    # Silicone oval mold seated inside tray cavity
    with s3d.facets(8):
        mold = s3d.at(s3d.material(s3d.cylinder("silicone_mold", 140, 24), *MOLD), x=-34, z=10)
        parts.append(mold)

        # Mixing cup & 3 pigment jars on +X side
        cup = s3d.at(s3d.material(s3d.cylinder("mixing_cup", 46, 56), *MOLD), x=82, y=-42, z=10)
        parts.append(cup)
        for i, mat in enumerate((RED, BLUE, YELW)):
            jar = s3d.at(s3d.material(s3d.cylinder(f"pigment_jar_{i}", 28, 42), *mat), x=72 + i * 34, y=44, z=10)
            parts.append(jar)

    # Terrazzo flecks on tray rim
    for i, fx in enumerate((-90, -20, 50, 100)):
        parts.append(s3d.at(s3d.material(s3d.box(f"fleck_{i}", 14, 14, 10), *FLECK), x=fx, y=-74, z=28))

    return s3d.assembly("hobby_terrazzo_casting_tray_kit", *parts)
