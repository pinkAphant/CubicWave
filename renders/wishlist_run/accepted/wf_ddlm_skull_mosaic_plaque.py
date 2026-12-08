"""Mosaic-inlaid skull wall plaque with turquoise and gold tiles."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
TURQ = ("ceramic", "#2596BE")
GOLD = ("brass", "#D8A84E")
BONE = ("ceramic", "#F2EFE6")
DARK = ("ceramic", "#1E2025")

WIDTH = 320
DEPTH = 60
HEIGHT = 380


def build():
    parts = []
    # Shield backing seated at z=0
    shield = s3d.at(
        s3d.material(s3d.box("walnut_shield_backing", WIDTH, 24, HEIGHT), *WALNUT),
        y=18,
        z=0,
    )
    parts.append(shield)

    # Relief calavera skull seated at z=0
    skull = s3d.at(
        s3d.material(s3d.box("calavera_skull_relief", 210, 36, 240), *BONE),
        y=-12,
        z=0,
    )
    parts.append(skull)

    # Eye sockets
    for side, sx in [("left", -48), ("right", 48)]:
        eye = s3d.at(
            s3d.material(s3d.box(f"eye_socket_{side}", 44, 14, 44), *DARK),
            x=sx,
            y=-32,
            z=140,
        )
        parts.append(eye)

    # Nose bridge
    nose = s3d.at(
        s3d.material(s3d.box("nose_bridge", 24, 14, 32), *DARK),
        y=-32,
        z=104,
    )
    parts.append(nose)

    # Jaw teeth
    teeth = s3d.at(
        s3d.material(s3d.box("jaw_teeth", 110, 14, 24), *BONE),
        y=-32,
        z=24,
    )
    parts.append(teeth)

    # Turquoise and gold mosaic tiles on forehead and cheeks
    for i, tx in enumerate([-70, 0, 70]):
        tile = s3d.at(
            s3d.material(s3d.box(f"forehead_tile_{i}", 36, 12, 36), *(TURQ if i % 2 == 0 else GOLD)),
            x=tx,
            y=-32,
            z=200,
        )
        parts.append(tile)

    return s3d.assembly("wf_ddlm_skull_mosaic_plaque", *parts)
