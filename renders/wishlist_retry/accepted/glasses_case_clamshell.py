"""Hard-shell pebble leather spectacle case cracked open with a folded frame."""
import sand3d as s3d

LEATHER = ("leather", "#2E4868")
VELVET = ("velvet", "#DCE0E6")
FRAME = ("plastic", "#22252A")
LENS = ("glass", "#D8EEF5")

WIDTH = 162
DEPTH = 68
HEIGHT = 44


def build():
    parts = []
    # Lower pebble shell (162 x 68 x 28)
    lower = s3d.at(
        s3d.material(s3d.box("case_lower_shell", WIDTH, DEPTH, 28), *LEATHER),
        z=0,
    )
    parts.append(lower)

    # Velvet lining recessed into lower shell
    lining = s3d.at(
        s3d.material(s3d.box("velvet_lining", WIDTH - 16, DEPTH - 16, 10), *VELVET),
        z=28,
    )
    parts.append(lining)

    # Folded spectacle frame resting on lining
    bridge = s3d.at(
        s3d.material(s3d.box("folded_frame_bridge", 28, 10, 10), *FRAME),
        z=34,
    )
    parts.append(bridge)
    for side, sx in [("left", -1), ("right", 1)]:
        rim = s3d.at(
            s3d.material(s3d.box(f"folded_lens_{side}", 56, 42, 10), *FRAME),
            x=sx * 46,
            z=34,
        )
        parts.append(rim)

    # Hinged upper lid cracked open at ~48 degrees around X axis
    lid_outer = s3d.at(
        s3d.material(s3d.box("case_upper_lid", WIDTH, DEPTH, 16), *LEATHER),
        z=28,
    )
    lid_velvet = s3d.at(
        s3d.material(s3d.box("velvet_lid_lining", WIDTH - 16, DEPTH - 16, 10), *VELVET),
        z=18,
    )
    lid_group = s3d.group("case_lid_group", lid_outer, lid_velvet)
    lid_group = s3d.at(lid_group, y=DEPTH // 2, z=28)
    lid_group = s3d.joint(
        "eyewear_case_hinge",
        lid_group,
        on=s3d.bbox(lower, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 90),
    )
    parts.append(lid_group)

    return s3d.assembly("glasses_case_clamshell", *parts)
