"""Wall-mounted articulated CRT monitor arm with 14-inch terminal."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
BEIGE = ("plastic", "#CFC6B2")
SCREEN = ("light", "#44DD66")


def build():
    parts = []
    # Heavy wall plate seated at z=0
    wall_plate = s3d.at(s3d.material(s3d.box("wall_plate", 420, 24, 460), *STEEL), y=258, z=0)
    parts.append(wall_plate)

    # Twin-link swivel arm
    with s3d.facets(8):
        lower_arm = s3d.at(s3d.material(s3d.cylinder("lower_swivel_arm", 36, 220), *STEEL), y=246, z=120, rx=90)
        upper_arm = s3d.at(s3d.material(s3d.cylinder("upper_swivel_arm", 32, 240), *STEEL), y=30, z=220, rx=90)
        parts.extend([lower_arm, upper_arm])

    # Tilted 14-inch CRT terminal (420 x 320 x 340)
    crt_body = s3d.at(s3d.material(s3d.box("crt_terminal_body", 420, 320, 340), *BEIGE), y=-110, z=120)
    crt_screen = s3d.at(s3d.material(s3d.box("crt_screen", 340, 16, 260), *SCREEN), y=-262, z=160)
    parts.extend([crt_body, crt_screen])

    return s3d.assembly("crt_wall_mounted_arm", *parts)
