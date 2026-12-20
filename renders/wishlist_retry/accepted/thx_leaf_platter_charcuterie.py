import sand3d as s3d

OAK = ("oak", "#a47647")
BRIE = ("plastic", "#facc15")
GRAPE = ("plastic", "#7c3aed")
CRACKER = ("oak", "#d9a05b")
FIG = ("plastic", "#4c1d95")


def build():
    parts = []
    with s3d.facets(8):
        board = s3d.extrude("maple_leaf_board", s3d.poly([(-190, -20), (-145, -20), (-145, -65), (-105, -65), (-105, -20), (-145, -20), (-145, -110), (-100, -110), (-100, -150), (-55, -150), (-55, -110), (0, -110), (0, -145), (45, -145), (45, -110), (100, -110), (100, -150), (145, -150), (145, -110), (190, -110), (190, -20), (145, -20), (145, -65), (105, -65), (105, -20), (145, -20), (145, 65), (100, 65), (100, 110), (55, 110), (55, 65), (0, 65), (0, 110), (-45, 110), (-45, 65), (-100, 65), (-100, 110), (-145, 110), (-145, 65), (-190, 65)]), 18)
        parts.append(s3d.material(board, *OAK))
        parts.append(s3d.at(s3d.material(s3d.wedge("brie_wedge", 90, 70, 35), *BRIE), x=-75, y=5, z=18))
        for i, (x, y) in enumerate([(-105, -55), (-75, -55), (-45, -55), (-90, -30), (-60, -30)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"grape_{i}", 28), *GRAPE), x=x, y=y, z=18))
        for i, (x, y) in enumerate([(45, -55), (75, -55), (105, -55), (60, -30), (90, -30)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"cracker_{i}", 24, 24, 10), *CRACKER), x=x, y=y, z=18))
        for i, x in enumerate((55, 95)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fig_half_{i}", 42, 20), *FIG), x=x, y=5, z=18))
    return s3d.assembly("thx_leaf_platter_charcuterie", *parts)
