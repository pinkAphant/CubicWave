"""Angular marble-and-brass civic phoenix spire, 1680 x 1280 x 3100 mm."""
import sand3d as s3d

CONCRETE = ("concrete", "#484B4D")
BRASS = ("brass", "#C89A43")
MARBLE = ("marble", "#E9E3D7")
MARBLE_SHADE = ("marble", "#CCC7BC")


def build():
    parts = [
        s3d.material(s3d.chamfer(s3d.at(s3d.box("dark_concrete_plinth_base", 1280, 1280, 240), z=0), 30), *CONCRETE),
        s3d.material(s3d.chamfer(s3d.at(s3d.box("stepped_concrete_plinth", 1080, 1080, 200), z=240), 25), *CONCRETE),
        s3d.material(s3d.at(s3d.box("plinth_upper_step", 820, 820, 120), z=440), *CONCRETE),
    ]
    # Radial solid flame wedges form an open, ember-like nest.
    for i in range(8):
        angle = i * 3.141592653589793 / 4
        flame = s3d.at(s3d.wedge(f"brass_ember_flame_{i}", 120, 220, 520),
                       x=260 * __import__("math").sin(angle), y=-260 * __import__("math").cos(angle), z=560, rz=i * 45)
        parts.append(s3d.material(flame, *BRASS))
    body = s3d.loft("ascending_angular_bird_body",
        s3d.at(s3d.polygon(6, 300), z=850),
        s3d.at(s3d.polygon(6, 440), z=1200),
        s3d.at(s3d.polygon(6, 350), z=1680),
        s3d.at(s3d.polygon(6, 250), z=2140),
        s3d.at(s3d.polygon(6, 130), z=2520))
    parts.append(s3d.material(body, *MARBLE))

    right = [(120, 1120), (320, 1290), (840, 2180), (710, 2210), (610, 1930),
             (570, 2270), (450, 2180), (400, 1830), (330, 2070), (230, 1910), (150, 1530)]
    for sx in (-1, 1):
        profile = [(sx * x, z) for x, z in right]
        wing = s3d.at(s3d.extrude(f"swept_flame_notched_wing_{sx}", s3d.poly(profile), 150), rx=90, y=-75)
        parts.append(s3d.material(wing, *MARBLE))
        rib = s3d.at(s3d.extrude(f"brass_wing_quill_{sx}", s3d.poly([(sx * 180, 1300), (sx * 245, 1350), (sx * 690, 2110), (sx * 630, 2040)]), 30), rx=90, y=-105)
        parts.append(s3d.material(rib, *BRASS))

    neck = s3d.loft("crested_skyward_neck",
        s3d.at(s3d.polygon(6, 220), y=0, z=2100),
        s3d.at(s3d.polygon(6, 190), y=-35, z=2480),
        s3d.at(s3d.polygon(6, 150), y=-80, z=2720))
    parts.append(s3d.material(neck, *MARBLE))
    beak = s3d.loft("skyward_pointed_beak",
        s3d.at(s3d.polygon(4, 160), y=-85, z=2670),
        s3d.at(s3d.polygon(4, 115), y=-105, z=2870),
        s3d.at(s3d.polygon(4, 20), y=-120, z=3100))
    parts.append(s3d.material(beak, *BRASS))
    for sx in (-1, 1):
        crest = s3d.at(s3d.extrude(f"marble_head_crest_{sx}", s3d.poly([(sx * 30, 2600), (sx * 90, 2620), (sx * 240, 2940), (sx * 130, 2810)]), 60), rx=90, y=20)
        parts.append(s3d.material(crest, *MARBLE_SHADE))
    return s3d.assembly("statue_marble_phoenix_spire", *parts)
