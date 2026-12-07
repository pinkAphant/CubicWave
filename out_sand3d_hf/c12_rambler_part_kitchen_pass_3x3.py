"""c12_rambler_part_kitchen_pass_3x3 — 3000 x 340 x 3000 mm kitchen-to-living breakfast pass-through partition.

Lower 1020 mm matte `ceramic` (#f0ede5) knee wall, side piers, and upper soffit (z=2150..3000)
leaving a wide 1700x1100 mm open serving aperture (explicitly open pass-through, no sash) topped by a
340 mm deep, 40 mm thick bullnose `oak` (#b88854) bar counter at z=1020..1060 mm.
"""
import sand3d as s3d

W, T, H = 3000, 340, 3000
OPEN_W, OPEN_H = 1700, 1100
OPEN_Z = 950
PIECE_META = {
    "no_collider": ["kitchen_counter"],
}


def build():
    knee_wall = s3d.material(
        s3d.at(s3d.box("kitchen_knee_wall", W, T, 1020), z=0),
        "ceramic",
        "#f0ede5",
    )
    # Y in [-170, -130] so the pier top spans [-170, -130] with zero co-planar overlap
    pier_left = s3d.material(
        s3d.at(s3d.box("kitchen_pier_left", 280, 40, 2150), x=-1360, y=-155, z=1020),
        "ceramic",
        "#f0ede5",
    )
    pier_right = s3d.material(
        s3d.at(s3d.box("kitchen_pier_right", 280, 40, 2150), x=+1360, y=-155, z=1020),
        "ceramic",
        "#f0ede5",
    )
    soffit = s3d.material(
        s3d.at(s3d.box("kitchen_soffit", W, T, 850), z=2150),
        "ceramic",
        "#f0ede5",
    )
    # Open Y in [-170, -130] so the counter top spans [-170, -130] with zero co-planar overlap
    counter_top = s3d.material(
        s3d.at(s3d.box("kitchen_counter", 1700, 40, 40), x=0, y=-155, z=1020),
        "oak",
        "#b88854",
    )

    return s3d.assembly(
        "c12_rambler_part_kitchen_pass_3x3",
        knee_wall,
        pier_left,
        pier_right,
        soffit,
        counter_top,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_part_kitchen_pass_3x3.glb")
