"""Stylized low-poly carnival waffle-cone pastry stall with twin irons and cone dispenser."""
import sand3d as s3d

CREAM = ("painted_metal", "#EDE4D0")
STEEL = ("steel", "#454B52")
BRASS = ("brass", "#D6A84C")
GLASS = ("glass", "#D8EEF2")
PINK = ("painted_metal", "#E88CA5")

WIDTH = 1850
DEPTH = 1250
HEIGHT = 2380


def build():
    parts = []
    # Stall base skirt seated at z=0
    skirt = s3d.at(s3d.material(s3d.box("stall_skirt", WIDTH, DEPTH, 880), *CREAM), z=0)
    counter = s3d.at(s3d.material(s3d.box("stall_counter", WIDTH + 40, DEPTH + 40, 60), *BRASS), z=880)
    parts.extend([skirt, counter])

    # Rear wall + twin side window posts
    rear_wall = s3d.at(s3d.material(s3d.box("rear_wall", WIDTH, 120, 1440), *CREAM), y=DEPTH // 2 - 60, z=940)
    post_l = s3d.at(s3d.material(s3d.box("front_post_l", 120, 120, 1440), *CREAM), x=-WIDTH // 2 + 60, y=-DEPTH // 2 + 60, z=940)
    post_r = s3d.at(s3d.material(s3d.box("front_post_r", 120, 120, 1440), *CREAM), x=WIDTH // 2 - 60, y=-DEPTH // 2 + 60, z=940)
    parts.extend([rear_wall, post_l, post_r])

    # Twin clamshell waffle irons on counter
    for idx, ix in enumerate((-420, 420)):
        iron = s3d.at(s3d.material(s3d.box(f"waffle_iron_{idx}", 340, 340, 140), *STEEL), x=ix, y=-120, z=940)
        lid = s3d.at(s3d.material(s3d.box(f"waffle_iron_lid_{idx}", 320, 320, 60), *BRASS), x=ix, y=-120, z=1080)
        parts.extend([iron, lid])

    # Cone dispenser tubes on rear wall
    with s3d.facets(8):
        for idx, cx in enumerate((-240, 0, 240)):
            tube = s3d.at(s3d.material(s3d.cylinder(f"cone_dispenser_{idx}", 110, 420), *CREAM), x=cx, y=DEPTH // 2 - 180, z=1280)
            parts.append(tube)

    # Ice-cream tub rail on counter
    tub_rail = s3d.at(s3d.material(s3d.box("icecream_tub_rail", 680, 260, 120), *STEEL), x=0, y=-280, z=940)
    parts.append(tub_rail)

    # Striped carnival canopy roof + signboard reaching z=2380
    roof = s3d.at(s3d.material(s3d.box("canopy_roof", WIDTH + 80, DEPTH + 80, 120), *CREAM), z=2080)
    valance = s3d.at(s3d.material(s3d.box("canopy_valance", WIDTH + 80, 40, 140), *PINK), y=-DEPTH // 2 - 40, z=2080)
    sign = s3d.at(s3d.material(s3d.box("kiosk_signboard", 1100, 80, 180), *BRASS), y=-DEPTH // 2 + 20, z=2200)
    parts.extend([roof, valance, sign])

    return s3d.assembly("ev_carnival_kiosk_waffle_cone_booth", *parts)
