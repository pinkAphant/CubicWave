"""Stylized low-poly midway photo-op cutout board with two oval face cutouts."""
import sand3d as s3d

PINE = ("pine", "#C4965A")
BLUE = ("painted_metal", "#3898C8")
YELLOW = ("painted_metal", "#F2C428")
STEEL = ("brushed_steel", "#AEB6BE")

WIDTH = 1600
DEPTH = 650
HEIGHT = 2050


def build():
    parts = []
    # Twin braced pine base skids seated at z=0
    for side, sx in [("left", -620), ("right", 620)]:
        skid = s3d.at(
            s3d.material(s3d.box(f"base_skid_{side}", 120, DEPTH, 60), *PINE),
            x=sx,
            z=0,
        )
        parts.append(skid)

    # Main painted_metal photo-op wall (1600 x 60 x 1990 at z=60..2050)
    wall = s3d.at(
        s3d.material(s3d.box("photo_op_wall", WIDTH, 60, HEIGHT - 60), *BLUE),
        y=120,
        z=60,
    )
    # Two oval face cutouts carved via s3d.cut
    with s3d.facets(12):
        cut_l = s3d.at(s3d.extrude("face_cut_l", s3d.ellipse(280, 360), 120), x=-320, y=180, z=1180, rx=90)
        cut_r = s3d.at(s3d.extrude("face_cut_r", s3d.ellipse(280, 360), 120), x=320, y=180, z=1180, rx=90)
    wall = s3d.cut(wall, cut_l, cut_r)
    parts.append(wall)

    # Yellow crown trim & side pilasters
    crown = s3d.at(
        s3d.material(s3d.box("crown_trim", WIDTH, 80, 80), *YELLOW),
        y=120,
        z=HEIGHT - 80,
    )
    parts.append(crown)

    for side, sx in [("left", -760), ("right", 760)]:
        pilaster = s3d.at(
            s3d.material(s3d.box(f"side_pilaster_{side}", 80, 90, HEIGHT - 140), *YELLOW),
            x=sx,
            y=120,
            z=60,
        )
        parts.append(pilaster)

    # Rear step stool connected to wall back (y=150..450)
    stool = s3d.at(
        s3d.material(s3d.box("rear_step_stool", 520, 300, 220), *PINE),
        y=300,
        z=0,
    )
    parts.append(stool)

    return s3d.assembly("ev_midway_signage_photo_cutout_board", *parts)
