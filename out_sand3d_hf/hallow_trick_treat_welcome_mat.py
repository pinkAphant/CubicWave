import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 760, 460, 20
COIR = ("oak", "#b5895a")
BLACK = ("painted_metal", "#181a1e")
ORANGE = ("painted_metal", "#ea580c")


def build():
    slab = s3d.at(s3d.chamfer(s3d.material(s3d.box("beveled_coir_slab", 760, 460, 10), *COIR), 3), z=0)
    parts = [slab]
    bat_profile = s3d.poly([(-70, 0), (-42, 12), (-25, 3), (-12, 18), (0, 7), (12, 18), (25, 3), (42, 12), (70, 0), (43, -13), (20, -7), (0, -20), (-20, -7), (-43, -13)])
    for y in (0,):
        for x in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.extrude("inlaid_bat_silhouette", bat_profile, 10), *BLACK), x=x, y=y, z=10))
    with s3d.facets(8):
        for x in (-330, 330):
            for y in (0,):
                parts.append(s3d.at(s3d.material(s3d.cylinder("corner_pumpkin_inlay", 48, 10), *ORANGE), x=x, y=y, z=10))
    return s3d.assembly("hallow_trick_treat_welcome_mat", *parts)
