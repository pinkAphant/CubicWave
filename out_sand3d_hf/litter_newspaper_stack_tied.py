"""litter_newspaper_stack_tied — curbside twine-tied recycling stack of folded broadsheets (380x300x290 mm).

Four slightly offset grey-cream `ceramic` (#CFC9BA) newsprint slabs with page-edge score
grooves, a dark masthead header strip, and crossed tan `pine` (#C9A96B) hemp-look twine band
frames cinching all four sides. Dynamic physics prop, 4 kg.
"""
import sand3d as s3d

PAPER = ("ceramic", "#CFC9BA")
INK = ("ceramic", "#3A3F46")
TWINE = ("pine", "#C9A96B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "newsprint_slab_1",
    "mass_kg": {"newsprint_slab_1": 4.0},
    "root_extras": {"propRole": "litter_newspaper_stack_tied", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def slab(name, z0, h, dx, dy):
    body = s3d.at(s3d.box(name, 360, 280, h), x=dx, y=dy, z=z0)
    groove = s3d.at(s3d.box(name + "_groove_cut", 380, 14, 14), x=dx, y=dy - 140, z=z0 + h // 2 - 7)
    return s3d.cut(body, groove)


def build():
    s1 = s3d.material(slab("newsprint_slab_1", 0, 60, 0, 0), *PAPER)
    s2 = s3d.material(slab("newsprint_slab_2", 60, 64, 2, -2), *PAPER)
    s3 = s3d.material(slab("newsprint_slab_3", 124, 64, -2, 2), *PAPER)
    s4 = s3d.material(slab("newsprint_slab_4", 188, 64, 2, 2), *PAPER)
    header = s3d.material(s3d.at(s3d.box("masthead_header_strip", 356, 276, 16), x=2, y=2, z=252), *INK)

    # crossed twine band frames (8 mm side walls), cinching all four sides over the top
    band_x = s3d.at(s3d.box("twine_band_x_outer", 380, 18, 290), z=0)
    band_x = s3d.cut(band_x, s3d.at(s3d.box("twine_band_x_inner", 364, 40, 274), z=-2))
    band_x = s3d.material(band_x, *TWINE)
    band_y = s3d.at(s3d.box("twine_band_y_outer", 18, 300, 286), z=0)
    band_y = s3d.cut(band_y, s3d.at(s3d.box("twine_band_y_inner", 40, 284, 266), z=-2))
    band_y = s3d.material(band_y, *TWINE)

    return s3d.assembly("litter_newspaper_stack_tied", s1, s2, s3, s4, header, band_x, band_y)
