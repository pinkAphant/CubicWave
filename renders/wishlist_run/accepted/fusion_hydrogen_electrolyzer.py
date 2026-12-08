"""Skid-mounted hydrogen electrolyzer and gas-separator rig."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
BRUSHED = ("brushed_steel", "#969CA2")
GLASS = ("glass", "#D8EEF4")
RED = ("painted_metal", "#B82E26")


def build():
    parts = []
    # Channel skid base (1150 x 780 x 80 at z=0)
    skid = s3d.at(s3d.material(s3d.box("skid_base", 1150, 780, 80), *STEEL), z=0)
    parts.append(skid)

    # Stacked plate cell (680 x 420 x 620 at z=80..700)
    cell_base = s3d.at(s3d.material(s3d.box("cell_base", 680, 420, 40), *BRUSHED), x=-120, z=80)
    cell_top = s3d.at(s3d.material(s3d.box("cell_top", 680, 420, 40), *BRUSHED), x=-120, z=660)
    parts.extend([cell_base, cell_top])
    for i in range(6):
        plate = s3d.at(s3d.material(s3d.box(f"cell_plate_{i}", 620, 360, 24), *BRUSHED), x=-120, z=140 + i * 84)
        parts.append(plate)

    # Twin glass bubbler columns (d=160, h=620 at z=80..700)
    with s3d.facets(16):
        for i, bx in enumerate((340, 500)):
            bubbler = s3d.at(s3d.material(s3d.cylinder(f"bubbler_{i}", 160, 620), *GLASS), x=bx, y=120, z=80)
            parts.append(bubbler)

        # H2 outlet manifold (d=60, h=680 at z=700..1380)
        manifold = s3d.at(s3d.material(s3d.cylinder("h2_manifold", 60, 680), *RED), x=340, y=-120, z=700)
        parts.append(manifold)

    return s3d.assembly("fusion_hydrogen_electrolyzer", *parts)
