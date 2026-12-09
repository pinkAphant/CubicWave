"""Armored portable micro-reactor briefcase with brass latches and status strip."""
import sand3d as s3d

ALU = ("aluminium", "#A2A8AE")
BRASS = ("brass", "#C49A42")
DARK = ("painted_metal", "#22252A")
AMBER = ("light", "#FFAA22")

W, D, H = 480, 360, 165


def build():
    parts = []
    # Main hollowed armored case (460 x 340 x 140 at z=0)
    case_outer = s3d.at(s3d.material(s3d.box("briefcase_body", 460, 340, 140), *ALU), z=0)
    case_cav = s3d.at(s3d.box("briefcase_cavity", 420, 300, 100), z=20)
    case = s3d.cut(case_outer, case_cav)
    parts.append(case)

    # Top lid rim (z=140..156)
    lid = s3d.at(s3d.material(s3d.box("briefcase_lid", 468, 348, 16), *ALU), z=140)
    parts.append(lid)

    # Recessed dark status strip on front (-Y)
    status = s3d.at(s3d.material(s3d.box("status_strip", 220, 12, 24), *AMBER), y=-172, z=68)
    parts.append(status)

    # Side cooling vents on +X
    with s3d.facets(6):
        for i in range(4):
            vent = s3d.at(
                s3d.material(s3d.box(f"side_vent_{i}", 12, 24, 72), *DARK),
                x=232,
                y=-90 + i * 60,
                z=40,
            )
            parts.append(vent)

    # Brass combination latches on front (+Y)
    for lx in (-150, 150):
        latch = s3d.at(
            s3d.material(s3d.box(f"brass_latch_{lx}", 44, 18, 48), *BRASS),
            x=lx,
            y=176,
            z=108,
        )
        parts.append(latch)

    # Top carry handle (z=156..165)
    for hx in (-90, 90):
        post = s3d.at(
            s3d.material(s3d.box(f"handle_post_{hx}", 16, 24, 9), *BRASS),
            x=hx,
            z=156,
        )
        parts.append(post)
    grip = s3d.at(
        s3d.material(s3d.box("handle_grip", 200, 26, 10), *DARK),
        z=155,
    )
    parts.append(grip)

    return s3d.assembly("fusion_nuclear_briefcase", *parts)
