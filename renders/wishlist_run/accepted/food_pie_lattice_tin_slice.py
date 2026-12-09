"""Crimped aluminum pie pan holding a lattice-crust cherry pie with one slice removed."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#D0D6DC")
OAK = ("oak", "#D49B58")
CHERRY = ("glossy_plastic", "#A81C24")


def build():
    parts = []
    with s3d.facets(12):
        # Crimped aluminum pie pan (250 dia x 36 mm)
        pan_outer = s3d.at(s3d.material(s3d.cylinder("pie_pan_outer", 250, 36), *ALUMINIUM), z=0)
        pan_cav = s3d.at(s3d.cylinder("pie_pan_cav", 226, 32), z=8)
        pan = s3d.cut(pan_outer, pan_cav)
        parts.append(pan)

        # Cherry filling (224 dia x 24 mm)
        filling = s3d.at(s3d.material(s3d.cylinder("cherry_filling", 224, 24), *CHERRY), z=8)
        parts.append(filling)

    # Oak lattice crust strips over the pie (skipping the removed slice wedge)
    for i in range(5):
        off = -80 + i * 40
        length = 220 if abs(off) <= 80 else 180
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_strip_x_{i}", length, 22, 10), *OAK), x=off, z=32))
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_strip_y_{i}", 22, length, 10), *OAK), y=off, z=42))

    return s3d.assembly("food_pie_lattice_tin_slice", *parts)
