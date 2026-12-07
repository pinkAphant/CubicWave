"""wall_breeze_block — mid-century coastal concrete breeze-block screen (3000 x 200 x 3000).

200 mm coastal concrete screen with 900 mm solid dado, 300 mm left/right piers
and top lintel, 2 rows x 5 cols of 45-degree rotated diamond apertures cut cleanly
through the upper bay (>= 84 mm solid concrete web around every cutout), and a
flush terracotta sill cap sitting in its dedicated cut slot.
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
CUT_D = 240

CONCRETE_MAT = ("concrete", "#eae5da")
SILL_MAT = ("concrete", "#d87a5e")


def build():
    screen = s3d.material(s3d.box("breeze_screen", W, T, H), *CONCRETE_MAT)
    cuts = [s3d.at(s3d.box("sill_slot", 2400, CUT_D, 60), y=0, z=900)]
    for cz in (1395, 2265):
        for cx in (-960, -480, 0, 480, 960):
            cuts.append(
                s3d.at(s3d.box("cell", 280, CUT_D, 280),
                       x=cx, y=0, z=cz, ry=45, anchor="center")
            )
    screen = s3d.cut(screen, *cuts)
    sill_cap = s3d.material(
        s3d.at(s3d.box("sill_cap", 2400, T, 60), y=0, z=900),
        *SILL_MAT,
    )
    return s3d.assembly("wall_breeze_block", screen, sill_cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_breeze_block_3x3.glb")
