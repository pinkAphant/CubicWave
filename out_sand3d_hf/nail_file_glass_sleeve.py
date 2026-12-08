import sand3d as s3d

GLASS = ("glass", "#DCEEF5")
LEATHER = ("leather", "#6B3D2E")
THREAD = ("fabric", "#C99B68")


def build():
    file_profile = s3d.poly([(-6, -74), (6, -74), (10, 62), (7, 74), (-7, 74), (-10, 62)], )
    crystal_file = s3d.at(s3d.material(s3d.extrude("etched_crystal_glass_file", file_profile, 10), *GLASS), z=0)
    sleeve = s3d.material(s3d.box("stitched_leather_pocket_sleeve", 22, 76, 14), *LEATHER)
    sleeve = s3d.at(s3d.cut(sleeve, s3d.at(s3d.box("pocket_opening_cutter", 14, 66, 10), y=8, z=0)), y=-36, z=4)
    return s3d.assembly("nail_file_glass_sleeve", sleeve, crystal_file)
