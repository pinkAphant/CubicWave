"""Six-sided tactile fidget cube with mini joystick, rollers, and click buttons (42x42x42 mm)."""
import sand3d as s3d

CUBE = ("plastic", "#2A2E36")
ACCENT = ("plastic", "#42B883")
BTN = ("plastic", "#E8EDF2")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("fidget_cube_body", 38, 38, 38), *CUBE), 4),
        s3d.at(s3d.material(s3d.box("switch_toggle", 10, 6, 8), *ACCENT), y=-19, z=16),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("joystick_nub", 14, 6), *ACCENT), z=38))
        for i, (bx, bz) in enumerate(((-8, 12), (8, 12), (-8, 26), (8, 26))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"click_btn_{i}", 7), *BTN), x=19, y=bx, z=bz))
    return s3d.assembly("junk_fidget_cube_6side", *parts)
