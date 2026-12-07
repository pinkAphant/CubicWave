"""C12 3000x140x3000 residential interior drywall partition wall seated at z=0.

120 mm core in matte warm white `ceramic` (#f0ede5) with 120 mm tall, 10 mm proud
white `birch` (#f7f5f0) baseboards and 75 mm crown molding strips on both ±Y faces.
"""
import sand3d as s3d

W, T, H = 3000, 140, 3000
CORE_T = 120
BASEBOARD_H = 120
MOLDING_H = 75

CORE_MAT = ("ceramic", "#f0ede5")
TRIM_MAT = ("birch", "#f7f5f0")

PIECE_META = {}


def build():
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", W, CORE_T, H), y=70 - CORE_T / 2),
        *CORE_MAT,
    )
    baseboard_l = s3d.material(
        s3d.at(s3d.box("baseboard_l", 1460, 12, BASEBOARD_H), x=-770, y=-86, z=0),
        *TRIM_MAT,
    )
    baseboard_r = s3d.material(
        s3d.at(s3d.box("baseboard_r", 1460, 12, BASEBOARD_H), x=770, y=-86, z=0),
        *TRIM_MAT,
    )
    molding_l = s3d.material(
        s3d.at(s3d.box("molding_l", W, 12, MOLDING_H), y=-86 - T / 2, z=H - MOLDING_H),
        *TRIM_MAT,
    )
    molding_r = s3d.material(
        s3d.at(s3d.box("molding_r", W, 12, MOLDING_H), y=-86 - T / 2, z=H - MOLDING_H),
        *TRIM_MAT,
    )
    return s3d.assembly(
        "c12_rambler_part_solid_3x3",
        core_wall, baseboard_l, baseboard_r, molding_l, molding_r,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_part_solid_3x3.glb")
