"""Rectangular upholstered storage ottoman with hinged lid, front at -Y (960x480x440 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4F3320")
FABRIC = ("fabric", "#5A6B78")
FABRIC2 = ("fabric", "#687A88")


def build():
    parts = []
    # Four short walnut bun feet
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-410, -170), (410, -170), (-410, 170), (410, 170))):
            foot = s3d.material(s3d.cylinder("bun_foot_%d" % i, 60, 50), *WALNUT)
            foot = s3d.at(foot, x=lx, y=ly, z=0)
            parts.append(foot)
    # Chest body with real interior cavity
    body = s3d.material(s3d.box("storage_chest_body", 940, 460, 290), *FABRIC)
    body = s3d.at(body, z=50)
    body = s3d.chamfer(body, 15)
    cavity = s3d.box("blanket_cavity", 860, 380, 250)
    cavity = s3d.at(cavity, z=90)
    body = s3d.cut(body, cavity)
    parts.append(body)
    # Floor of cavity (visible base panel)
    floor = s3d.at(s3d.material(s3d.box("cavity_floor", 868, 388, 10), *FABRIC), z=90)
    parts.append(floor)
    # Separate padded lid, hinged along rear +Y edge
    lid = s3d.material(s3d.box("padded_lid", 960, 480, 100), *FABRIC2)
    lid = s3d.chamfer(lid, 20)
    lid = s3d.at(lid, y=0, z=340)
    lid_group = s3d.group("lid_leaf", lid)
    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 88))
    parts.append(lid_group)
    return s3d.assembly("ottoman_storage_hinged", *parts)
