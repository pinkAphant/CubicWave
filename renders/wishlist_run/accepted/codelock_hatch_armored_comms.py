"""Wall-mounted armored comms junction hatch with hinged cover and keypad."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
COVER = ("painted_metal", "#5C646C")
KEYPAD = ("light", "#44DD66")


def build():
    parts = []
    # Heavy recessed steel box seated at z=0
    box_outer = s3d.at(s3d.material(s3d.box("comms_box", 640, 180, 740), *STEEL), y=20, z=0)
    box_cut = s3d.at(s3d.box("comms_box_cut", 560, 140, 660), y=-10, z=40)
    parts.append(s3d.cut(box_outer, box_cut))

    # Armored conduit stubs on top
    for cx in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"conduit_{cx}", 60, 60, 60), *STEEL), x=cx, y=20, z=680))

    # Hinged painted_metal cover plate
    cover_plate = s3d.at(s3d.material(s3d.box("comms_cover", 580, 24, 680), *COVER), y=-76, z=30)
    hinge = s3d.joint(
        "comms_hatch_hinge",
        cover_plate,
        on=s3d.bbox(box_outer, "-X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 110),
    )
    parts.append(hinge)

    # Glowing digital keypad on cover
    parts.append(s3d.at(s3d.material(s3d.box("comms_keypad", 120, 16, 160), *KEYPAD), x=180, y=-92, z=280))

    return s3d.assembly("codelock_hatch_armored_comms", *parts)
