"""wall_corrugated_steel — industrial corrugated steel bay (3000 x 220 x 3000).

Core steel backing sits between dark H-beam end columns (flush +100 interior);
hazard-yellow kickplate and 11 proud vertical corrugated ribs project toward -Y.
"""
import sand3d as s3d

W, D, H = 3000, 220, 3000
COL_W, KICK_H = 180, 260
BAY_W = W - 2 * COL_W  # 2640 mm between end columns

STEEL_BACK = ("steel", "#828b94")
STEEL_RIB = ("steel", "#9ea6af")
HBEAM_DARK = ("painted_metal", "#2a3038")
HAZARD_YELLOW = ("painted_metal", "#e6b822")

PIECE_META = {
    "no_collider": ["ribs_steel"],
}


def build():
    # Core backing narrowed to bay width between H-beams to avoid co-planar overlap
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", BAY_W, 190, H), y=5, z=0),
        *STEEL_BACK,
    )
    col_l = s3d.material(
        s3d.at(s3d.box("col_l", COL_W, D, H), x=-(W - COL_W) / 2, y=-10, z=0),
        *HBEAM_DARK,
    )
    col_r = s3d.material(
        s3d.at(s3d.box("col_r", COL_W, D, H), x=+(W - COL_W) / 2, y=-10, z=0),
        *HBEAM_DARK,
    )
    kickplate = s3d.material(
        s3d.at(s3d.box("kickplate", BAY_W, 30, KICK_H), y=-105, z=0),
        *HAZARD_YELLOW,
    )

    ribs = [
        s3d.material(
            s3d.at(s3d.box("ribs_steel", 80, 26, H - KICK_H), x=-1100 + i * 220, y=-103, z=KICK_H),
            *STEEL_RIB,
        )
        for i in range(11)
    ]
    ribs_steel = s3d.join(ribs[0], *ribs[1:])

    return s3d.assembly(
        "wall_corrugated_steel",
        core_wall,
        col_l,
        col_r,
        kickplate,
        ribs_steel,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_corrugated_steel_3x3.glb")
