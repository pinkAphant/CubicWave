"""Glass-top oak display cigar humidor 280x220x120 mm with four cigars and brass hygrometer."""
import sand3d as s3d

WIDTH = 280
DEPTH = 220
HEIGHT = 120
WALL_T = 16

OAK = ("oak", "#8C6038")
GLASS = ("glass", "#D8EEF4")
CIGAR = ("bark", "#6E4628")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    # Carve true open-top oak humidor box cavity (box depth 200 mm so hardware stays within 220 mm)
    outer_box = s3d.at(s3d.material(s3d.box("humidor_outer_box", WIDTH, DEPTH - 20, 96), *OAK), z=0)
    cavity = s3d.at(s3d.box("humidor_cavity", WIDTH - 2 * WALL_T, DEPTH - 20 - 2 * WALL_T, 84), z=14)
    body = s3d.cut(outer_box, cavity)
    parts.append(body)

    # Four cigars resting inside the open cavity
    with s3d.facets(10):
        for i, cx in enumerate((-75, -25, 25, 75), 1):
            cigar = s3d.at(s3d.material(s3d.cylinder(f"cigar_{i}", 22, 146), *CIGAR), x=cx, y=-73, z=26, rx=-90)
            band = s3d.at(s3d.material(s3d.cylinder(f"cigar_band_{i}", 24, 16), *BRASS), x=cx, y=30, z=26, rx=-90)
            parts.extend([cigar, band])

    # Brass front hygrometer & hinges (flush contact with outer_box)
    with s3d.facets(10):
        hygro = s3d.at(s3d.material(s3d.cylinder("brass_hygrometer", 42, 14), *BRASS), y=-(DEPTH - 20) // 2 + 2, z=48, rx=90)
        parts.append(hygro)
    for sx in (-80, 80):
        parts.append(s3d.at(s3d.material(s3d.box(f"hinge_{sx}", 28, 12, 18), *BRASS), x=sx, y=(DEPTH - 20) // 2 + 4, z=84))

    # Windowed lid frame + glass pane seated on top (z=96..120)
    lid_frame = s3d.at(s3d.material(s3d.box("humidor_lid_frame", WIDTH, DEPTH - 20, 24), *OAK), z=96)
    lid_cut = s3d.at(s3d.box("lid_window_cut", WIDTH - 56, DEPTH - 76, 30), z=93)
    lid = s3d.cut(lid_frame, lid_cut)
    glass_pane = s3d.at(s3d.material(s3d.box("lid_glass_pane", WIDTH - 52, DEPTH - 72, 8), *GLASS), z=104)
    parts.extend([lid, glass_pane])
    return s3d.assembly("cigar_humidor_glasstop", *parts)
