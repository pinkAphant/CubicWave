"""Standing coffin vanity mirror with oak coffin molding and rear easel strut."""
import sand3d as s3d

OAK = ("oak", "#2A211C")
GLASS = ("glass", "#C8DCE6")

W, D, H = 480, 90, 1020


def build():
    parts = []
    # Oak coffin molding frame (outer 480 x 90 x 1020)
    bot_rail = s3d.at(s3d.material(s3d.box("coffin_frame_bottom", 480, 90, 48), *OAK), x=0, y=0, z=0)
    top_rail = s3d.at(s3d.material(s3d.box("coffin_frame_top", 480, 90, 48), *OAK), x=0, y=0, z=972)
    left_stile = s3d.at(s3d.material(s3d.box("coffin_frame_left", 48, 90, 924), *OAK), x=-216, y=0, z=48)
    right_stile = s3d.at(s3d.material(s3d.box("coffin_frame_right", 48, 90, 924), *OAK), x=216, y=0, z=48)
    parts.extend([bot_rail, top_rail, left_stile, right_stile])

    # Reflective glass mirror pane seated inside frame
    mirror_pane = s3d.at(s3d.material(s3d.box("coffin_mirror_pane", 384, 16, 924), *GLASS), x=0, y=-10, z=48)
    parts.append(mirror_pane)

    # Rear easel strut connecting mirror pane to back of frame
    strut = s3d.at(s3d.material(s3d.box("coffin_easel_strut", 48, 44, 620), *OAK), x=0, y=23, z=120)
    parts.append(strut)

    return s3d.assembly("sd_coffin_shelf_wall_mirror_coffin", *parts)
