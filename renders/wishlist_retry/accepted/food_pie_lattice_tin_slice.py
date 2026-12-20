"""Crimped aluminum pie pan holding a lattice-crust cherry pie with one slice removed (250x250x65 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#D0D6DC")
OAK = ("oak", "#D49B58")
CHERRY = ("glossy_plastic", "#A81C24")


def build():
    parts = []
    with s3d.facets(12):
        pan = s3d.at(s3d.material(s3d.cylinder("crimped_pie_pan", 250, 32), *ALU), z=0)
        pan = s3d.cut(pan, s3d.at(s3d.cylinder("pan_cavity", 226, 26), z=8))
        parts.append(pan)
        filling = s3d.at(s3d.material(s3d.cylinder("cherry_filling", 222, 22), *CHERRY), z=8)
        parts.append(filling)
    # lattice strips over the 3/4 remaining sector
    for i, x in enumerate((-75, -25, 25, 75)):
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_strip_x_{i}", 22, 220, 10), *OAK), x=x, z=30))
    for i, y in enumerate((-75, -25, 25, 75)):
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_strip_y_{i}", 220, 22, 10), *OAK), y=y, z=40))
    return s3d.assembly("food_pie_lattice_tin_slice", *parts)
