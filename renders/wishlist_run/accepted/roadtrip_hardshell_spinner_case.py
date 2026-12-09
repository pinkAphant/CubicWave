"""Ribbed hardshell spinner suitcase with telescoping handle and four casters."""
import sand3d as s3d

BLUE = ("plastic", "#2e5896")
ALU = ("aluminium", "#c4ccd2")
RUBBER = ("rubber", "#22252a")
LOCK = ("plastic", "#1e2024")


def build():
    parts = []
    # Four twin-wheel spinner casters at z=0..64
    with s3d.facets(10):
        for i, (cx, cy) in enumerate(((-190, -100), (-190, 100), (190, -100), (190, 100))):
            for j, wx in enumerate((-18, 18)):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_wheel_{i}_{j}", 48, 16), *RUBBER),
                    x=cx + wx,
                    y=cy,
                    z=24,
                    ry=90,
                )
                parts.append(wheel)

    # Main grooved clamshell case (z=48..660)
    case_outer = s3d.at(s3d.material(s3d.box("spinner_case_body", 480, 280, 612), *BLUE), z=48)
    groove_f = s3d.at(s3d.box("groove_f", 420, 16, 480), y=-138, z=110)
    groove_b = s3d.at(s3d.box("groove_b", 420, 16, 480), y=138, z=110)
    case_body = s3d.cut(case_outer, groove_f, groove_b)
    parts.append(case_body)

    # Side TSA lock on +X face
    parts.append(s3d.at(s3d.material(s3d.box("tsa_lock", 16, 56, 72), *LOCK), x=232, z=520))

    # Telescoping aluminium handle on -Y face (handle_slide, 0..220 mm)
    h_bar = s3d.at(s3d.material(s3d.box("handle_grip_bar", 220, 28, 28), *ALU), y=-126, z=712)
    h_rod_l = s3d.at(s3d.material(s3d.box("handle_rod_l", 20, 20, 120), *ALU), x=-90, y=-126, z=592)
    h_rod_r = s3d.at(s3d.material(s3d.box("handle_rod_r", 20, 20, 120), *ALU), x=90, y=-126, z=592)
    handle_grp = s3d.group("spinner_handle_group", h_bar, h_rod_l, h_rod_r)
    parts.append(s3d.joint("handle_slide", handle_grp, on=s3d.bbox(case_body, "-Y+Z"), kind="prismatic", axis="Z", range=(0, 220)))

    return s3d.assembly("roadtrip_hardshell_spinner_case", *parts)
