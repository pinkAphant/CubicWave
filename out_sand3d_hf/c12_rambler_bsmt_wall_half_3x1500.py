"""C12 3000x250x1500 mm split-level half-storey foundation stem wall seated at z=0 (bridges ySteps 0..6):

1380 mm poured `concrete` (#848582) wall with beveled exterior frost-line water-table drip cap at z=1320..1380 mm and
120 mm `pine` (#c89d66) pressure-treated sill plate on top.
"""
import sand3d as s3d

W, T, H = 3000, 250, 1500
CONCRETE = ("concrete", "#848582")
SILL = ("pine", "#c89d66")


def build():
    wall = s3d.material(s3d.box("wall", W, T, 1320), *CONCRETE)
    s3d.chamfer(wall, 12, "bottom side")
    cap = s3d.material(s3d.at(s3d.box("cap", W, T, 60), z=1320), *CONCRETE)
    s3d.chamfer(cap, 12, "top side")
    plate = s3d.material(s3d.at(s3d.box("sill_plate", W, T, 120), z=1380), *SILL)
    return s3d.assembly("c12_rambler_bsmt_wall_half_3x1500", wall, cap, plate)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_half_3x1500x250mm.glb")
