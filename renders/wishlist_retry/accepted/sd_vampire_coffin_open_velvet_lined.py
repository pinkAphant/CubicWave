"""sd_vampire_coffin_open_velvet_lined — 780x2050x620 mm hexagonal vampire coffin, lid_hinge joint."""
import sand3d as s3d

WALNUT = ("walnut", "#341E16")
VELVET = ("velvet", "#801622")
BRASS = ("brass", "#D4A23E")


def build():
    # hexagonal coffin body: 6-facet prism, hollowed for the velvet lining
    body = s3d.extrude("coffin_body", s3d.poly([
        (0, -1025), (390, -620), (390, 620), (0, 1025), (-390, 620), (-390, -620),
    ]), 580)
    body = s3d.at(body, z=0)
    cavity = s3d.at(s3d.extrude("coffin_cavity", s3d.poly([
        (0, -905), (320, -560), (320, 560), (0, 905), (-320, 560), (-320, -560),
    ]), 300), z=300)
    body = s3d.cut(body, cavity)
    body = s3d.material(body, *WALNUT)

    # plush crimson velvet lining and pillow inside the cavity
    lining = s3d.at(s3d.extrude("velvet_lining", s3d.poly([
        (0, -880), (300, -540), (300, 540), (0, 880), (-300, 540), (-300, -540),
    ]), 20), z=300)
    lining = s3d.material(lining, *VELVET)
    pillow = s3d.at(s3d.box("velvet_pillow", 420, 300, 90), y=560, z=320)
    pillow = s3d.material(pillow, *VELVET)

    # brass side handles
    handles = []
    with s3d.facets(6):
        for i, (x, y) in enumerate(((390, -300), (-390, -300), (390, 300), (-390, 300))):
            handles.append(s3d.at(s3d.material(s3d.cylinder("brass_handle_%d" % i, 40, 120), *BRASS), x=x, y=y, z=300))

    # hinged lid: walnut slab with a velvet top pad, pivoting on the -X side
    lid = s3d.extrude("coffin_lid", s3d.poly([
        (0, -1025), (390, -620), (390, 620), (0, 1025), (-390, 620), (-390, -620),
    ]), 40)
    lid = s3d.at(lid, z=0)
    lid = s3d.material(lid, *WALNUT)
    lid_pad = s3d.at(s3d.box("lid_velvet_pad", 560, 1500, 20), z=40)
    lid_pad = s3d.material(lid_pad, *VELVET)
    lid = s3d.group("coffin_lid_group", lid, lid_pad)
    s3d.at(lid, z=580)
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "-X+Z"), axis="Y", range=(0, 100))

    return s3d.assembly("sd_vampire_coffin_open_velvet_lined", body, lining, pillow, *handles, lid)
