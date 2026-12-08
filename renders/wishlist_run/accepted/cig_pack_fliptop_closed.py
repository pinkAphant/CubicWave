"""Classic painted_metal and fabric flip-top cigarette pack seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C43228")
CREAM = ("fabric", "#F0ECE2")
GOLD = ("brass", "#D8A84E")
FOIL = ("glass", "#E8EEF2")


def build():
    parts = []
    # Lower pack body (56 x 24 x 72)
    body = s3d.at(s3d.material(s3d.box("pack_body", 56, 24, 72), *RED), z=0)
    parts.append(body)

    # Gold foil band around lower pack
    band = s3d.at(s3d.material(s3d.box("gold_foil_band", 57, 25, 14), *GOLD), z=24)
    parts.append(band)

    # Cream fabric top band
    top_band = s3d.at(s3d.material(s3d.box("cream_top_band", 56, 24, 12), *CREAM), z=72)
    parts.append(top_band)

    # Flip-top lid (z=84..88)
    lid = s3d.at(s3d.material(s3d.box("flip_top_lid", 54, 22, 4), *RED), z=84)
    parts.append(lid)

    # Cellophane seam strip on front
    seam = s3d.at(s3d.material(s3d.box("cellophane_seam", 48, 2, 68), *FOIL), y=-12, z=8)
    parts.append(seam)

    return s3d.assembly("cig_pack_fliptop_closed", *parts)
