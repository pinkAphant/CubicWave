"""wall_clapboard_doorframe — cream clapboard walkthrough doorframe (3000 x 240 x 3000).

Static 900 x 2100 clear walkthrough opening via panel_left, panel_right, lintel;
molded white door casing ('door_casing'), flanking stone porch plinths
('porch_plinth'), and warm porch sconce ('porch_sconce'), all marked no_collider.
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
OW, OH = 900, 2100

WALL_MAT = ("pine", "#f4ebd9")
TRIM_MAT = ("plastic", "#f7f5ef")
PLINTH_MAT = ("concrete", "#8e8a80")
LIGHT_MAT = ("light", "#ffcf70")

PIECE_META = {"no_collider": ["door_casing", "porch_plinth", "porch_sconce"]}


def build():
    side = (W - OW) / 2
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", side, T, H), x=-(W / 2 - side / 2)),
        *WALL_MAT,
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", side, T, H), x=+(W / 2 - side / 2)),
        *WALL_MAT,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OW, T, H - OH), z=OH),
        *WALL_MAT,
    )

    # Molded white casing around the 900 x 2100 opening (stepped -Y relief)
    door_casing = s3d.material(
        s3d.at(s3d.box("door_casing", 120, 28, OH), x=-510, y=-114, z=0),
        *TRIM_MAT,
    )
    for part in (
        s3d.at(s3d.box("casing_r", 120, 28, OH), x=+510, y=-114, z=0),
        s3d.at(s3d.box("casing_arch", 1180, 34, 140), y=-117, z=OH),
        s3d.at(s3d.box("casing_crown", 1240, 40, 50), y=-120, z=OH + 140),
    ):
        door_casing = s3d.join(door_casing, s3d.material(part, *TRIM_MAT))

    # Stone porch plinth flanking the doorway casing (X <= -570 and X >= +570)
    plinth_w = W / 2 - 570
    porch_plinth = s3d.material(
        s3d.at(s3d.box("porch_plinth", plinth_w, 20, 240),
               x=-(W / 2 - plinth_w / 2), y=-110, z=0),
        *PLINTH_MAT,
    )
    porch_plinth = s3d.join(
        porch_plinth,
        s3d.material(
            s3d.at(s3d.box("plinth_r", plinth_w, 20, 240),
                   x=+(W / 2 - plinth_w / 2), y=-110, z=0),
            *PLINTH_MAT,
        ),
    )

    # Warm glowing porch sconce beside doorway casing
    porch_sconce = s3d.material(
        s3d.at(s3d.box("porch_sconce", 100, 40, 180), x=640, y=-120, z=1750),
        *LIGHT_MAT,
        emission=0.9,
    )

    return s3d.assembly(
        "wall_clapboard_doorframe",
        panel_left, panel_right, lintel,
        door_casing, porch_plinth, porch_sconce,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_clapboard_doorframe_3x3.glb")
