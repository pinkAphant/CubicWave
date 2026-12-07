"""C12 3000x3000x1100 mm modular 4-way skate pyramid corner quadrant seated at z=0 (4 rotated instances form a complete 6000x6000 street pyramid): 200 mm concrete slab rising via two perpendicular 26-degree hip banks meeting along a 45-degree transfer spine to a 900x900 flat tabletop corner at z=1100."""
import sand3d as s3d

W, D = 3000, 3000
BASE_H = 200
TOP = 1100
CONC = ("concrete", "#d6d2c6")

PIECE_META = {"colliderMode": "trimesh"}


def build():
    slab = s3d.material(s3d.box("pyramid_base_slab", W, D, BASE_H), *CONC)
    # south bank: full-width slope rising toward +Y, top edge at y=600
    bank_s = s3d.material(s3d.wedge("pyramid_bank_south", W, 2100, TOP - BASE_H), *CONC)
    bank_s = s3d.at(bank_s, y=-450, z=BASE_H)
    # west bank: slope rising toward +X across the back strip (y 600..1500)
    bank_w = s3d.material(s3d.wedge("pyramid_bank_west", 900, 2100, TOP - BASE_H), *CONC)
    bank_w = s3d.at(bank_w, rz=90, x=-450, y=1050, z=BASE_H)
    # 900x900 tabletop corner at z=1000..1100 (x 600..1500, y 600..1500)
    table = s3d.material(s3d.box("pyramid_tabletop", 900, 900, TOP - BASE_H), *CONC)
    table = s3d.at(table, x=1050, y=1050, z=BASE_H)
    return s3d.assembly("c12_skate_pyramid_corner_3x3", slab, bank_s, bank_w, table)
