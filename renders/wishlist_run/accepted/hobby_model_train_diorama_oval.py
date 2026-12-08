"""Tabletop HO-scale model railway oval diorama with locomotive and pine trees."""
import sand3d as s3d

OAK = ("oak", "#5A3820")
GRASS = ("grass", "#3A7A3E")
STEEL = ("steel", "#98A0A8")
RED = ("painted_metal", "#C92424")
PINE = ("leaf", "#1F5E2C")
TRUNK = ("bark", "#4A2E18")

W, D, H = 920, 620, 140


def build():
    parts = []
    # Oak-framed grass board (920 x 620 x 40 at z=0)
    frame_outer = s3d.at(s3d.material(s3d.box("oak_frame_outer", W, D, 40), *OAK), z=0)
    frame_cut = s3d.at(s3d.box("oak_frame_cut", W - 40, D - 40, 44), z=-2)
    frame = s3d.cut(frame_outer, frame_cut)
    grass_bed = s3d.at(s3d.material(s3d.box("grass_board", W - 40, D - 40, 28), *GRASS), z=0)
    parts.extend([frame, grass_bed])

    # Oval steel track (outer 760 x 460, inner 640 x 340, z=28..44)
    track_outer = s3d.at(s3d.material(s3d.box("oval_track_outer", 760, 460, 16), *STEEL), z=28)
    track_cut = s3d.at(s3d.box("oval_track_cut", 640, 340, 24), z=24)
    track = s3d.cut(track_outer, track_cut)
    parts.append(track)

    # Tiny red locomotive on front track (y = -200)
    loco_body = s3d.at(s3d.material(s3d.box("locomotive_body", 140, 56, 56), *RED), x=-120, y=-200, z=44)
    loco_cab = s3d.at(s3d.material(s3d.box("locomotive_cab", 56, 56, 40), *RED), x=-160, y=-200, z=100)
    parts.extend([loco_body, loco_cab])

    # Miniature pine trees on grass bed (z = 28..140)
    with s3d.facets(6):
        for idx, (tx, ty) in enumerate([(-220, 40), (0, 60), (220, 40), (-140, -40), (140, -40)]):
            trunk = s3d.at(s3d.material(s3d.cylinder(f"pine_trunk_{idx}", 20, 40), *TRUNK), x=tx, y=ty, z=28)
            foliage = s3d.at(s3d.material(s3d.cone(f"pine_foliage_{idx}", 76, 72), *PINE), x=tx, y=ty, z=68)
            parts.extend([trunk, foliage])

    return s3d.assembly("hobby_model_train_diorama_oval", *parts)
