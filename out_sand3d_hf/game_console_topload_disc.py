"""Chunky mid-90s warm-grey top-loading disc game console with revolute disc_lid_hinge."""
import sand3d as s3d

GREY_MAIN = ("plastic", "#C8C9C3")
GREY_DARK = ("plastic", "#787B78")
BAY_DARK = ("plastic", "#2B2E33")


def build():
    parts = []
    # Stepped square chassis (270 x 196 x 54 at z=0..54)
    chassis = s3d.at(s3d.material(s3d.box("console_chassis", 270, 196, 54), *GREY_MAIN), z=0)
    parts.append(chassis)

    # Twin protruding front controller/memory port blocks (y = -98..-74)
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_port_left", 52, 14, 24), *GREY_DARK), x=-66, y=-95, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_port_right", 52, 14, 24), *GREY_DARK), x=66, y=-95, z=14))

    # Circular power/reset/open buttons on top deck (z = 50..60)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("power_btn", 22, 10), *GREY_DARK), x=-98, y=-54, z=50))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reset_btn", 18, 10), *GREY_DARK), x=-98, y=-22, z=50))
        parts.append(s3d.at(s3d.material(s3d.cylinder("open_btn", 24, 10), *GREY_DARK), x=98, y=-54, z=50))

        # Internal disc spindle bay
        bay = s3d.at(s3d.material(s3d.cylinder("disc_bay", 122, 10), *BAY_DARK), y=6, z=48)
        parts.append(bay)

        # Circular hinged top disc cover on revolute joint `disc_lid_hinge` (z = 56..68)
        disc_lid = s3d.at(s3d.material(s3d.cylinder("disc_lid_cover", 134, 12), *GREY_MAIN), y=6, z=56)
        parts.append(s3d.joint("disc_lid_hinge", disc_lid, on=s3d.bbox(chassis, "+Y+Z"), kind="revolute", axis="X", range=(0, 82)))

    return s3d.assembly("game_console_topload_disc", *parts)
