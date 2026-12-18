"""Double-slot wedding band velvet box."""
import sand3d as s3d

IVORY = ("velvet", "#EAE2D4")
BRASS = ("brass", "#D4A23E")
CHROME = ("chrome", "#D0D8E0")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.box("double_slot_case", 140, 95, 48), *IVORY), z=0)
        base = s3d.cut(base, s3d.at(s3d.box("twin_slot_cavity", 120, 75, 20), z=28))
        brass = s3d.at(s3d.material(s3d.torus("brass_wedding_band", 28, 10), *BRASS), x=-28, z=18)
        chrome = s3d.at(s3d.material(s3d.torus("chrome_wedding_band", 28, 10), *CHROME), x=28, z=18)
        lid = s3d.at(s3d.material(s3d.box("hinged_lid", 140, 95, 24), *IVORY), z=48)
        s3d.joint("lid_hinge", lid, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 105))
    return s3d.assembly("sd_velvet_ring_box_double_slot_wedding", base, brass, chrome, lid)
