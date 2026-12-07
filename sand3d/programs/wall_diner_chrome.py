"""wall_diner_chrome — Streamline Moderne chrome-and-turquoise diner facade (3000 x 240 x 3000).

Turquoise glossy dado, cream ceramic frieze, chrome end piers and horizontal
speedline ribs projecting to Y = -140, panoramic glass bay, and glowing neon pink tubes.
"""
import sand3d as s3d

W, H, CORE_T = 3000, 3000, 200
DADO_H, WIN_H, FRIEZE_H = 1050, 1300, 650
PIER_W = 250

DADO_TURQ = ("glossy_plastic", "#24c4c8")
FRIEZE_CREAM = ("ceramic", "#f5f0e1")
CHROME = ("chrome", "#e6e8ea")
GLASS = ("glass", "#89def2")
NEON_PINK = ("light", "#ff2d95")

PIECE_META = {
    "no_collider": ["chrome_ribs", "neon_pink"],
}


def build():
    dado_wall = s3d.material(
        s3d.at(s3d.box("dado_wall", W, CORE_T, DADO_H), y=0, z=0),
        *DADO_TURQ,
    )
    frieze_wall = s3d.material(
        s3d.at(s3d.box("frieze_wall", W, CORE_T, FRIEZE_H), y=0, z=DADO_H + WIN_H),
        *FRIEZE_CREAM,
    )
    pier_l = s3d.material(
        s3d.at(s3d.box("pier_l", PIER_W, CORE_T, WIN_H), x=-(W - PIER_W) / 2, y=0, z=DADO_H),
        *CHROME,
    )
    pier_r = s3d.material(
        s3d.at(s3d.box("pier_r", PIER_W, CORE_T, WIN_H), x=+(W - PIER_W) / 2, y=0, z=DADO_H),
        *CHROME,
    )
    window_glass = s3d.material(
        s3d.at(s3d.box("window_glass", W - 2 * PIER_W, 40, WIN_H), y=30, z=DADO_H),
        *GLASS,
        opacity=0.45,
    )

    ribs = [
        s3d.material(s3d.at(s3d.box("chrome_ribs", W, 40, 40), y=-120, z=zc), *CHROME)
        for zc in (240, 540, 840, 2560, 2820)
    ]
    chrome_ribs = s3d.join(ribs[0], *ribs[1:])

    tubes = [
        s3d.material(
            s3d.at(s3d.box("neon_pink", W, 24, 24), y=-112, z=zc),
            *NEON_PINK,
            emission=1.2,
        )
        for zc in (1000, 2370)
    ]
    neon_pink = s3d.join(tubes[0], *tubes[1:])

    return s3d.assembly(
        "wall_diner_chrome",
        dado_wall,
        frieze_wall,
        pier_l,
        pier_r,
        window_glass,
        chrome_ribs,
        neon_pink,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_diner_chrome_3x3.glb")
