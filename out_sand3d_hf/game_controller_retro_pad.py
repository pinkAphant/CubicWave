"""Chunky retro dogbone 6-button game controller with D-pad and 4 jewel-colored buttons."""
import sand3d as s3d

GREY = ("plastic", "#C6C9C4")
RUBBER_BLK = ("rubber", "#23262A")
BTN_RED = ("glossy_plastic", "#D93B34")
BTN_YELLOW = ("glossy_plastic", "#E8B838")
BTN_BLUE = ("glossy_plastic", "#386FC9")
BTN_GREEN = ("glossy_plastic", "#3AA65C")


def build():
    parts = []
    # Center bridge (z = 4..18, stepped inside 0..22 lobes)
    parts.append(s3d.at(s3d.material(s3d.box("pad_bridge", 82, 46, 14), *GREY), z=4))

    # Rounded circular end lobes (total X = 146 mm, Y = 64 mm)
    with s3d.facets(12):
        lobe_l = s3d.material(s3d.cylinder("lobe_left", 64, 22), *GREY)
        lobe_r = s3d.material(s3d.cylinder("lobe_right", 64, 22), *GREY)
        parts.append(s3d.at(lobe_l, x=-41, z=0))
        parts.append(s3d.at(lobe_r, x=41, z=0))

    # Black rubber cross D-pad on left (non-overlapping 3-piece cross, z = 18..28)
    parts.append(s3d.at(s3d.material(s3d.box("dpad_vert", 10, 26, 10), *RUBBER_BLK), x=-41, z=18))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_left", 10, 10, 10), *RUBBER_BLK), x=-51, z=18))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_right", 10, 10, 10), *RUBBER_BLK), x=-31, z=18))

    # Slanted start/select pills
    parts.append(s3d.at(s3d.material(s3d.box("select_pill", 14, 10, 10), *RUBBER_BLK), x=-10, y=-4, z=16, rz=24))
    parts.append(s3d.at(s3d.material(s3d.box("start_pill", 14, 10, 10), *RUBBER_BLK), x=10, y=-4, z=16, rz=24))

    # 4 jewel-colored face buttons
    with s3d.facets(6):
        btns = [
            (41, 12, BTN_BLUE), (41, -12, BTN_GREEN),
            (29, 0, BTN_YELLOW), (53, 0, BTN_RED),
        ]
        for idx, (bx, by, bmat) in enumerate(btns, 1):
            btn = s3d.material(s3d.cylinder(f"face_btn_{idx}", 12, 10), *bmat)
            parts.append(s3d.at(btn, x=bx, y=by, z=18))

    return s3d.assembly("game_controller_retro_pad", *parts)
