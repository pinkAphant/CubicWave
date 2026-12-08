"""Open electromechanical telephone relay rack with five solenoid relay shelves."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
BRASS = ("brass", "#C49A42")
COPPER = ("copper", "#C67B48")
DARK = ("painted_metal", "#23262A")

W, D, H = 780, 420, 1920


def build():
    parts = []
    # Four corner channel posts (36 x 36 x 1920)
    for name, px, py in [
        ("post_fl", -372, -192),
        ("post_fr", 372, -192),
        ("post_bl", -372, 192),
        ("post_br", 372, 192),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 36, 36, H), *STEEL), x=px, y=py, z=0))

    # Top and bottom perimeter cross rails
    for zname, rz in [("bottom", 0), ("top", 1884)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_front_{zname}", 708, 24, 36), *STEEL), y=-192, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_back_{zname}", 708, 24, 36), *STEEL), y=192, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_left_{zname}", 24, 348, 36), *STEEL), x=-372, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_right_{zname}", 24, 348, 36), *STEEL), x=372, z=rz))

    # Five horizontal shelves of brass and copper solenoid relay banks
    for i in range(5):
        sz = 240 + i * 340
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_deck_{i}", 708, 348, 20), *STEEL), z=sz))
        for j, rx in enumerate([-210, 0, 210]):
            mat = BRASS if (i + j) % 2 == 0 else COPPER
            parts.append(s3d.at(s3d.material(s3d.box(f"relay_bank_{i}_{j}", 180, 220, 140), *mat), x=rx, z=sz + 20))

    # Vertical cable harnesses along inner sides
    with s3d.facets(10):
        for side, hx in [("left", -330), ("right", 330)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"harness_{side}", 28, 1840), *DARK), x=hx, y=120, z=40))

    return s3d.assembly("tape_telecom_relay_frame", *parts)
