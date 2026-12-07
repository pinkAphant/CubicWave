"""Modern 15-inch brushed aluminium clamshell laptop with articulated lid."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#CDD2D8")
KEY_BLACK = ("plastic", "#24272C")
GLASS = ("glass", "#1A222D")


def build():
    # Lower base (14 mm thick + 4 mm proud keyboard/trackpad = 18 mm, lid 14 mm = 32 mm total)
    base = s3d.at(
        s3d.material(s3d.box("laptop_lower_base", 356, 244, 14), *ALUMINIUM),
        z=0,
    )
    kbd_well = s3d.at(
        s3d.material(s3d.box("keyboard_well", 300, 108, 10), *KEY_BLACK),
        x=0,
        y=34,
        z=8,
    )
    trackpad = s3d.at(
        s3d.material(s3d.box("trackpad_pad", 120, 74, 10), *KEY_BLACK),
        x=0,
        y=-68,
        z=8,
    )

    # Upper lid group (14 mm thick at z=18..32)
    lid_shell = s3d.at(
        s3d.material(s3d.box("laptop_upper_lid", 356, 244, 14), *ALUMINIUM),
        z=18,
    )
    display_glass = s3d.at(
        s3d.material(s3d.box("display_glass_pane", 332, 214, 6), *GLASS),
        x=0,
        y=4,
        z=16,
    )
    lid_group = s3d.group("laptop_lid_group", lid_shell, display_glass)

    lid_joint = s3d.joint(
        "lid_hinge",
        lid_group,
        on=s3d.bbox(base, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 130),
    )

    return s3d.assembly("tech_laptop_clamshell", base, kbd_well, trackpad, lid_joint)
