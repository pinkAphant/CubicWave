"""Digital bedside clock with pivoting side ceiling-projection barrel (148x64x96mm)."""
import sand3d as s3d

WIDTH = 148
DEPTH = 64
HEIGHT = 96

BODY_DARK = ("plastic", "#282C34")
BEZEL_SILVER = ("aluminium", "#B8C0C8")
DISPLAY_GLOW = ("light", "#48C8FF")


def build():
    parts = []
    # Main clock body (118x64x96mm, shifted x=-15 so +X side holds projection barrel)
    clock_base = s3d.at(s3d.material(s3d.box("clock_foot_pad", 114, 58, 10), *BODY_DARK), x=-15, z=0)
    clock_body = s3d.at(s3d.material(s3d.box("clock_housing", 118, DEPTH, HEIGHT - 18), *BODY_DARK), x=-15, z=10)
    parts.extend([clock_base, clock_body])

    # Front digital LED display screen
    display_screen = s3d.at(s3d.material(s3d.box("led_time_screen", 94, 6, 48), *DISPLAY_GLOW), x=-15, y=-DEPTH // 2 + 1, z=28)
    parts.append(display_screen)

    # Top snooze bar
    snooze_bar = s3d.at(s3d.material(s3d.box("snooze_button", 58, 22, 8), *BEZEL_SILVER), x=-15, y=4, z=HEIGHT - 8)
    parts.append(snooze_bar)

    # Pivoting side projection barrel on +X face (x=44..74 -> total W=148mm)
    with s3d.facets(10):
        proj_arm = s3d.at(s3d.material(s3d.cylinder("proj_barrel", 26, 62), *BODY_DARK), x=59, z=24)
        proj_lens = s3d.at(s3d.material(s3d.cylinder("proj_lens_glow", 18, 10), *DISPLAY_GLOW), x=59, z=84)
    proj_grp = s3d.group("proj_arm_group", proj_arm, proj_lens)
    s3d.joint("proj_arm_tilt", proj_grp, on=s3d.bbox(clock_body, "+X"), kind="revolute", axis="X", range=(-45, 90))
    parts.append(proj_grp)

    return s3d.assembly("projection_clock_beam", *parts)
