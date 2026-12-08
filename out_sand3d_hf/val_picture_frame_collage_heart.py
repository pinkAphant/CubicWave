import sand3d as s3d

WHITE = ("painted_metal", "#faf7f2")
GLASS = ("glass", "#e6f4f8")

WIDTH = 440
DEPTH = 35
HEIGHT = 420


def build():
    outer = [(-155, 185), (-205, 240), (-220, 310), (-190, 380), (-125, 420), (-55, 408), (0, 355), (55, 408), (125, 420), (190, 380), (220, 310), (205, 240), (155, 185), (0, 0)]
    frame = s3d.at(s3d.material(s3d.extrude("sculpted_heart_frame", s3d.poly(outer), 35), *WHITE), y=0, z=0, rx=90)
    parts = [frame]
    openings = [(-98, 292, 86, 96), (0, 326, 82, 92), (98, 292, 86, 96), (-70, 182, 90, 94), (70, 182, 90, 94), (0, 78, 82, 88)]
    for i, (x, z, w, h) in enumerate(openings):
        cutter = s3d.at(s3d.box(f"photo_cavity_{i}", w, 70, h), x=x, y=0, z=z - h // 2)
        frame = s3d.cut(frame, cutter)
        parts.append(s3d.at(s3d.material(s3d.box(f"photo_pane_{i}", w, 10, h), *GLASS), x=x, y=-25, z=z - h // 2))
    parts[0] = frame
    return s3d.assembly("val_picture_frame_collage_heart", *parts)
