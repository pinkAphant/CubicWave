"""Minimalist 68 mm oak wooden cube bedside clock with glowing digits."""
import sand3d as s3d

OAK = ("oak", "#9E7444")
GLOW = ("light", "#FFE4A8")


def build():
    cube = s3d.material(s3d.box("oak_cube", 68, 68, 68), *OAK)
    cube = s3d.at(cube, z=0)

    # Glowing digital time display recessed into the front face (-Y)
    display = s3d.material(s3d.box("glow_display", 44, 10, 22), *GLOW)
    display = s3d.at(display, y=-30, z=23)

    return s3d.assembly("alarm_clock_wood_cube", cube, display)
