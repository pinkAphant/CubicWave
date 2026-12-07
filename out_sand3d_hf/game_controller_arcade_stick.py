"""Heavy tabletop fighting-game arcade joystick controller box with walnut side cheeks."""
import sand3d as s3d

METAL_DARK = ("painted_metal", "#262A30")
WALNUT = ("walnut", "#6C4628")
CHROME = ("chrome", "#DCE1E6")
BALL_RED = ("glossy_plastic", "#DC352E")
BTN_WHITE = ("glossy_plastic", "#ECEAE4")
BTN_BLUE = ("glossy_plastic", "#2B66C2")


def build():
    parts = []
    # Sloped dark steel chassis (292 mm wide x 220 mm deep, 48 mm front -> 72 mm rear)
    side_pts = [(-110, 0), (110, 0), (110, 72), (-110, 48)]
    chassis = s3d.material(s3d.extrude("arcade_chassis", s3d.poly(side_pts), 292), *METAL_DARK)
    parts.append(s3d.at(chassis, x=-146, z=0, rx=90, rz=90))

    # Chunky walnut side cheeks (24 x 220 x 76 at x = +-158 -> total X = 340 mm)
    parts.append(s3d.at(s3d.material(s3d.box("cheek_left", 24, 220, 76), *WALNUT), x=-158, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cheek_right", 24, 220, 76), *WALNUT), x=158, z=0))

    # Chrome joystick shaft + bright red 38 mm ball top on left (max Z = 126 mm)
    with s3d.facets(8):
        shaft = s3d.material(s3d.cylinder("joystick_shaft", 12, 46), *CHROME)
        ball = s3d.material(s3d.sphere("joystick_ball", 38), *BALL_RED)
        parts.append(s3d.at(shaft, x=-84, y=-10, z=50))
        parts.append(s3d.at(ball, x=-84, y=-10, z=88))

    # 6 convex arcade buttons in two curved rows on right
    btn_specs = [
        (14, -28, BTN_RED := BALL_RED), (52, -20, BTN_WHITE), (90, -24, BTN_BLUE),
        (14, 14, BTN_RED), (52, 22, BTN_WHITE), (90, 18, BTN_BLUE),
    ]
    with s3d.facets(6):
        for idx, (bx, by, bmat) in enumerate(btn_specs, 1):
            btn = s3d.material(s3d.cylinder(f"arcade_btn_{idx}", 28, 18), *bmat)
            parts.append(s3d.at(btn, x=bx, y=by, z=58))

    return s3d.assembly("game_controller_arcade_stick", *parts)
