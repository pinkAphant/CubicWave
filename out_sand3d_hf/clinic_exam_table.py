"""Medical clinic examination table with sliding footstep, drawers, and teal bed."""
import sand3d as s3d

PUTTY = ("painted_metal", "#E8EAE4")
RUBBER = ("rubber", "#22252A")
TEAL = ("leather", "#2F8A8C")
CHROME = ("chrome", "#D0D7DE")
PAPER = ("plastic", "#F4F4EE")

WIDTH = 740
DEPTH = 1520
HEIGHT = 880


def build():
    parts = []
    # Compact pedestal base (560 x 1140 x 680) hollowed for front footstep & side drawers
    base_outer = s3d.at(
        s3d.material(s3d.box("exam_pedestal_base", 560, 1140, 680), *PUTTY),
        z=0,
    )
    step_cut = s3d.at(s3d.box("exam_step_cavity", 520, 420, 160), y=-420, z=20)
    dr_cut = s3d.at(s3d.box("exam_dr_cavity", 420, 1020, 240), x=140, y=20, z=340)
    pedestal = s3d.cut(base_outer, step_cut, dr_cut)
    parts.append(pedestal)

    # Sliding front patient footstep via step_slide (protrudes 4 mm forward from y=-570)
    step_slab = s3d.at(s3d.material(s3d.box("exam_step_slab", 480, 340, 100), *PUTTY), y=-434, z=26)
    step_tread = s3d.at(s3d.material(s3d.box("exam_step_tread", 440, 280, 12), *RUBBER), y=-434, z=126)
    step_grp = s3d.group("exam_step_group", step_slab, step_tread)
    parts.append(s3d.joint("step_slide", step_grp, on=s3d.bbox(pedestal, "-Y"), kind="prismatic", axis="-Y", range=(0, 280)))

    # 3 side-mounted supply drawers via exam_drawer_1..3 (x=-36..+284, overlapping dr_face without coplanar +280)
    for idx, dy in enumerate([-320, 20, 360], start=1):
        dr_box = s3d.at(s3d.material(s3d.box(f"exam_dr_{idx}_box", 320, 290, 180), *PUTTY), x=124, y=dy, z=360)
        dr_face = s3d.at(s3d.material(s3d.box(f"exam_dr_{idx}_face", 20, 304, 200), *PUTTY), x=290, y=dy, z=350)
        dr_pull = s3d.at(s3d.material(s3d.box(f"exam_dr_{idx}_pull", 16, 120, 18), *CHROME), x=304, y=dy, z=440)
        grp = s3d.group(f"exam_dr_{idx}_grp", dr_box, dr_face, dr_pull)
        parts.append(s3d.joint(f"exam_drawer_{idx}", grp, on=s3d.bbox(pedestal, "+X"), kind="prismatic", axis="X", range=(0, 340)))

    # Thick teal leather upholstered exam bed (740 x 1520 at z=680..880)
    bed_main = s3d.at(s3d.material(s3d.box("exam_bed_pad", WIDTH, 1020, 140), *TEAL), y=-250, z=680)
    bed_back = s3d.at(s3d.material(s3d.box("exam_bed_backrest", WIDTH - 8, 500, 120), *TEAL), y=514, z=706, rx=14)
    parts.extend([bed_main, bed_back])

    # Crisp white paper-roll holder at head (+Y)
    with s3d.facets(8):
        paper_roll = s3d.at(
            s3d.material(s3d.cylinder("exam_paper_roll", 84, 560), *PAPER),
            x=-280,
            y=640,
            z=740,
            ry=90,
        )
        parts.append(paper_roll)

    return s3d.assembly("clinic_exam_table", *parts)
