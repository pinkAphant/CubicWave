"""Herbalist Mortar & Pestle Table 780x540x860 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
MARBLE = ("marble", "#DCD8CE")
BRASS = ("brass", "#C99A3B")
LEAF = ("leaf", "#3E7A3A")


def build():
    parts = []
    # Four stout oak legs (60x60x720)
    for i, (lx, ly) in enumerate(((-350, -230), (350, -230), (-350, 230), (350, 230))):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{i}", 60, 60, 720), *OAK), x=lx, y=ly, z=0))

    # Thick butcher-block benchtop (780 x 540 x 40 at z=720..760)
    top = s3d.at(s3d.material(s3d.box("butcher_block_top", 780, 540, 40), *OAK), x=0, y=0, z=720)
    parts.append(top)

    # Carved marble mortar bowl (hollowed cylinder at z=760..860)
    with s3d.facets(10):
        mortar_outer = s3d.at(s3d.material(s3d.cylinder("marble_mortar", 220, 100), *MARBLE), x=-140, y=0, z=760)
        mortar_cut = s3d.at(s3d.cylinder("mortar_cavity", 160, 76), x=-140, y=0, z=784)
        mortar = s3d.cut(mortar_outer, mortar_cut)
        parts.append(mortar)

        # Resting pestle (cylinder tilted into mortar)
        pestle = s3d.at(s3d.material(s3d.cylinder("marble_pestle", 36, 180), *MARBLE), x=-140, y=20, z=784, rx=-28)
        parts.append(pestle)

        # Two small brass herb bowls on the right
        for i, bx in enumerate((120, 260)):
            bowl = s3d.at(s3d.material(s3d.cylinder(f"herb_bowl_{i}", 110, 48), *BRASS), x=bx, y=0, z=760)
            herbs = s3d.at(s3d.material(s3d.sphere(f"herb_mound_{i}", 76), *LEAF), x=bx, y=0, z=790)
            parts.extend([bowl, herbs])

    return s3d.assembly("apothecary_mortar_pestle_table", *parts)
