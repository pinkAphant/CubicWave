"""Heavy horizontal-sliding armored blast door with hazard stripe and codelock."""
import sand3d as s3d

STEEL = ("steel", "#3A3E44")
RUST = ("painted_metal", "#6E4228")
HAZARD = ("painted_metal", "#E0B428")
LED = ("light", "#FF5522")

W, D, H = 1300, 340, 2200


def build():
    parts = []
    # Armored overhead rail frame (1300 x 340 x 2200)
    parts.append(s3d.at(s3d.material(s3d.box("frame_post_l", 110, D, H), *STEEL), x=-595, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_post_r", 110, D, H), *STEEL), x=595, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 1080, D, 180), *STEEL), x=0, z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("frame_threshold", 1080, D, 60), *STEEL), x=0, z=0))

    # Ribbed rust blast leaf with yellow hazard stripe
    leaf = s3d.at(s3d.material(s3d.box("blast_leaf", 1060, 120, 1940), *RUST), x=0, y=20, z=60)
    parts.append(leaf)
    for rz in (380, 820, 1260, 1700):
        parts.append(s3d.at(s3d.material(s3d.box(f"leaf_rib_{rz}", 1020, 24, 60), *STEEL), x=0, y=-48, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("hazard_stripe", 1020, 24, 120), *HAZARD), x=0, y=-48, z=960))

    # Glowing codelock keypad on right post
    parts.append(s3d.at(s3d.material(s3d.box("codelock_box", 120, 60, 180), *STEEL), x=595, y=-190, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 70, 16, 40), *LED), x=595, y=-222, z=1220))

    # Sliding joint for blast leaf
    s3d.joint(
        "blast_door_slide",
        leaf,
        on=s3d.bbox(parts[2], "-X-Z"),
        kind="prismatic",
        axis="X",
        range=(0, 850),
    )

    return s3d.assembly("codelock_hatch_keypad_blast", *parts)
