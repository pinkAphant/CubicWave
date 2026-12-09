"""Industrial bipedal cargo-loader exo-frame seated at z=0 (1100x920x1950 mm)."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D4A624")
STEEL = ("steel", "#383C40")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    with s3d.facets(14):
        for sx, tag in ((-1, "l"), (1, "r")):
            parts.append(s3d.at(s3d.material(s3d.box(f"footpad_{tag}", 280, 420, 60), *STEEL), x=sx * 340, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shin_{tag}", 150, 560), *YELLOW), x=sx * 340, z=60))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"piston_{tag}", 90, 520), *STEEL), x=sx * 340, y=-110, z=80))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"thigh_{tag}", 170, 520), *YELLOW), x=sx * 340, z=620))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hip_{tag}", 200, 120), *STEEL), x=sx * 340, z=1140))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"upper_arm_{tag}", 110, 420), *YELLOW), x=sx * 490, z=1300, ry=12 * sx))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pincer_{tag}", 90, 300), *STEEL), x=sx * 520, z=1650, ry=-10 * sx))
        parts.append(s3d.at(s3d.material(s3d.box("hip_block", 760, 340, 220), *YELLOW), z=1240))
        parts.append(s3d.at(s3d.material(s3d.box("operator_seat", 420, 380, 120), *DARK), z=1460))
        parts.append(s3d.at(s3d.material(s3d.box("seat_back", 420, 90, 420), *DARK), y=170, z=1580))
        parts.append(s3d.at(s3d.material(s3d.box("console", 300, 200, 260), *STEEL), y=-320, z=1460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("joystick_l", 40, 160), *DARK), x=-90, y=-320, z=1720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("joystick_r", 40, 160), *DARK), x=90, y=-320, z=1720))
        for sx, tag in ((-1, "l"), (1, "r")):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"roll_post_f_{tag}", 60, 480), *YELLOW), x=sx * 380, y=-260, z=1460))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"roll_post_b_{tag}", 60, 480), *YELLOW), x=sx * 380, y=260, z=1460))
        parts.append(s3d.at(s3d.material(s3d.box("roll_top", 880, 640, 60), *YELLOW), z=1940))
    return s3d.assembly("robotics_bipedal_loader_frame", *parts)
