"""Bamboo cube tissue box cover with pulled white tissue peak on top (128x128x165 mm)."""
import sand3d as s3d

BAMBOO = ("oak", "#C6935A")
SLOT = ("walnut", "#4E301B")
TISSUE = ("fabric", "#FAF9F5")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("tissue_cube", 126, 126, 126), *BAMBOO), 4),
        s3d.at(s3d.material(s3d.box("tissue_slot", 64, 22, 4), *SLOT), z=124),
        s3d.at(s3d.material(s3d.box("tissue_peak_a", 52, 18, 42), *TISSUE), z=126, ry=14),
        s3d.at(s3d.material(s3d.box("tissue_peak_b", 44, 16, 36), *TISSUE), x=8, z=126, ry=-16),
    ]
    return s3d.assembly("nightstand_tissue_box_cube", *parts)
