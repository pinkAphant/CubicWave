"""Classic burgundy velvet hinged engagement ring box with faceted diamond."""
import sand3d as s3d

VELVET = ("velvet", "#7A1628")
BRASS = ("brass", "#D4A23E")
CHROME = ("chrome", "#DCE4EC")
DIAMOND = ("glass", "#E6F8FF")

W, D, H = 90, 90, 85


def build():
    parts = []
    # Chamfered square velvet case base (z=0..48)
    base_outer = s3d.at(s3d.material(s3d.box("ring_box_base", 90, 90, 48), *VELVET), z=0)
    base_cav = s3d.at(s3d.box("ring_box_base_cav", 74, 74, 36), z=14)
    base = s3d.cut(base_outer, base_cav)
    parts.append(base)

    # Brass push clasp on front (-Y)
    with s3d.facets(8):
        clasp = s3d.at(s3d.material(s3d.cylinder("brass_push_clasp", 14, 10), *BRASS), y=-40, z=34, rx=90)
        parts.append(clasp)

    # Chrome ring band + faceted diamond seated inside base cavity
    with s3d.facets(8):
        ring_band = s3d.at(s3d.material(s3d.torus("chrome_ring_band", 22, 6), *CHROME), z=14)
        diamond = s3d.at(s3d.material(s3d.cone("faceted_diamond", 16, 18, d2=4), *DIAMOND), z=32)
        parts.extend([ring_band, diamond])

    # Hinged velvet lid (z=48..85)
    lid_outer = s3d.at(s3d.material(s3d.box("ring_box_lid", 90, 90, 37), *VELVET), z=48)
    lid_cav = s3d.at(s3d.box("ring_box_lid_cav", 74, 74, 24), z=46)
    lid = s3d.cut(lid_outer, lid_cav)
    lid_grp = s3d.group("ring_lid_group", lid)
    parts.append(s3d.joint("ring_lid_hinge", lid_grp, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 105)))

    return s3d.assembly("sd_velvet_ring_box_classic_hinged_diamond", *parts)
