"""Chopped-roof 1932 hotrod coupe with exposed V8, headers, and fat rear slicks."""
import sand3d as s3d

RED = ("painted_metal", "#B82424")
CHROME = ("chrome", "#CFD6DC")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#9ED0EC")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # Four wheels seated at z=0 (d=640 front, d=720 rear slicks)
    with s3d.facets(14):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_f_{sx}", 640, 220), *RUBBER), x=sx * 770, y=-1240, z=320, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rim_f_{sx}", 380, 236), *CHROME), x=sx * 770, y=-1240, z=320, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_r_{sx}", 720, 260), *RUBBER), x=sx * 770, y=1180, z=360, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rim_r_{sx}", 420, 276), *CHROME), x=sx * 770, y=1180, z=360, ry=90))

    # Long low hood + chopped-roof coupe cabin
    parts.append(s3d.at(s3d.material(s3d.box("hood", 1560, 1520, 460), *RED), y=-1080, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("cabin", 1520, 1420, 520), *RED), y=420, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("roof", 1360, 1180, 120), *RED), y=460, z=1280))
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1280, 40, 380), *GLASS), y=-300, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("side_glass_l", 40, 960, 320), *GLASS), x=-760, y=420, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("side_glass_r", 40, 960, 320), *GLASS), x=760, y=420, z=880))

    # Upright chrome radiator shell + exposed V8 engine + side headers
    parts.append(s3d.at(s3d.material(s3d.box("grille", 760, 80, 340), *CHROME), y=-1860, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("v8_block", 420, 520, 320), *STEEL), y=-1320, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("header_l", 60, 680, 60), *CHROME), x=-800, y=-1240, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("header_r", 60, 680, 60), *CHROME), x=800, y=-1240, z=480))
    return s3d.assembly("roadtrip_hotrod_deuce_coupe", *parts)
