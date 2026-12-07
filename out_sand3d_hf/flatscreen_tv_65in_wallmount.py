"""65-inch wall-mounted flatscreen TV with steel VESA bracket, screen facing -Y (1450x90x840 mm)."""
import sand3d as s3d

STEEL = ("steel", "#2C3035")
HOUSING = ("glossy_plastic", "#1B1E23")
GLASS = ("glass", "#12171D")
LED = ("light", "#4FD18B")


def build():
    parts = []
    # Housing and inset screen
    housing = s3d.material(s3d.box("tv_housing", 1450, 45, 840), *HOUSING)
    housing = s3d.at(housing, z=0)
    housing = s3d.chamfer(housing, 6)
    parts.append(housing)
    screen = s3d.material(s3d.box("screen_glass", 1420, 12, 810), *GLASS)
    screen = s3d.at(screen, y=-28, z=15)
    parts.append(screen)
    with s3d.facets(6):
        led = s3d.material(s3d.sphere("power_led", 16), *LED)
    led = s3d.at(led, y=-22, z=20)
    parts.append(led)
    # Standoff spacers housing -> wall plate
    for i, sx in enumerate((-150, 150)):
        with s3d.facets(8):
            spacer = s3d.material(s3d.cylinder("standoff_%d" % i, 30, 20), *STEEL)
        spacer = s3d.at(spacer, x=sx, y=33, z=420, rx=90)
        parts.append(spacer)
    # Steel wall plate
    plate = s3d.material(s3d.box("wall_plate", 260, 20, 460), *STEEL)
    plate = s3d.at(plate, y=30, z=190)
    parts.append(plate)
    # Twin bracket risers and horizontal arms
    riser_l = s3d.material(s3d.box("bracket_riser_l", 45, 45, 340), *STEEL)
    riser_l = s3d.at(riser_l, x=-272, y=37, z=280)
    riser_r = s3d.material(s3d.box("bracket_riser_r", 45, 45, 340), *STEEL)
    riser_r = s3d.at(riser_r, x=272, y=37, z=280)
    arm_l = s3d.material(s3d.box("bracket_arm_l", 500, 45, 60), *STEEL)
    arm_l = s3d.at(arm_l, x=-267, y=37, z=585)
    arm_r = s3d.material(s3d.box("bracket_arm_r", 500, 45, 60), *STEEL)
    arm_r = s3d.at(arm_r, x=267, y=37, z=585)
    parts += [riser_l, riser_r, arm_l, arm_r]
    return s3d.assembly("flatscreen_tv_65in_wallmount", *parts)
