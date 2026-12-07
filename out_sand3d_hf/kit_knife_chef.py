"""Heavy low-poly chef knife lying flat on its side at z=0, 54x310x24 mm."""
import sand3d as s3d

WALNUT = ("walnut", "#58361E")
BRASS = ("brass", "#D9AB4E")
STEEL = ("brushed_steel", "#DCE1E6")


def build():
    # contoured walnut handle 32 x 126 x 24 at z=0
    handle = s3d.material(s3d.box("contoured_walnut_handle", 32, 126, 24), *WALNUT)
    handle = s3d.at(handle, y=-48, z=0)
    # steel bolster heel overlapping handle end and blade root
    heel = s3d.material(s3d.box("steel_bolster_heel", 46, 16, 20), *STEEL)
    heel = s3d.at(heel, y=19, z=2)
    # sweeping triangular blade, 10 mm thick, stepped to z=7..17
    blade_prof = s3d.poly([(-27, 0), (27, 0), (27, 174), (8, 164), (-27, 140)], fillet=0)
    blade = s3d.material(s3d.extrude("blade", blade_prof, 10), *STEEL)
    blade = s3d.at(blade, y=24, z=7)
    # 3 flush brass rivets through the handle (axis along Z)
    rivets = []
    for i, y in enumerate((-84, -48, -12)):
        with s3d.facets(8):
            r = s3d.material(s3d.cylinder("brass_rivet_%d" % i, 10, 40), *BRASS)
        r = s3d.at(r, x=-20, y=y, z=12, ry=90)
        rivets.append(r)
    return s3d.assembly("kit_knife_chef", handle, heel, blade, *rivets)
