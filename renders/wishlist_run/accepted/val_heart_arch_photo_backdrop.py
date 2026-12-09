"""Giant floral and balloon heart-shaped photo arch with weighted brass base."""
import sand3d as s3d

WIDTH = 1950
DEPTH = 460
HEIGHT = 2100

BRASS = ("brass", "#D4A843")
PINK = ("plastic", "#EC4899")
RED = ("plastic", "#DC2626")
WHITE = ("plastic", "#FAF7F2")


def build():
    parts = []
    # Weighted brass heart-contour base seated at z=0
    base = s3d.at(s3d.material(s3d.box("heart_arch_base", 1950, 460, 40), *BRASS), z=0)
    parts.append(base)

    # Heart-contour brass frame (12-gon outer minus inner)
    heart_pts = [
        (0, 0), (-420, 320), (-780, 680), (-820, 1080),
        (-680, 1380), (-400, 1480), (-180, 1340), (0, 1120),
        (180, 1340), (400, 1480), (680, 1380), (820, 1080),
        (780, 680), (420, 320),
    ]
    frame_outer = s3d.extrude("heart_frame_outer", s3d.poly(heart_pts), 60)
    frame_inner_pts = [(int(x * 0.88), int((y - 740) * 0.86) + 740) for x, y in heart_pts]
    frame_inner = s3d.extrude("heart_frame_inner", s3d.poly(frame_inner_pts), 80)
    frame = s3d.cut(frame_outer, frame_inner)
    frame = s3d.at(s3d.material(frame, *BRASS), z=620, rx=90)
    parts.append(frame)

    # Asymmetric draped balloons and roses along the heart contour
    with s3d.facets(8):
        for i, (bx, bz, mat) in enumerate([
            (-680, 1520, PINK), (-420, 1640, RED), (-160, 1560, WHITE),
            (160, 1560, PINK), (420, 1640, RED), (680, 1520, WHITE),
            (-760, 1180, RED), (760, 1180, PINK),
        ]):
            balloon = s3d.at(s3d.material(s3d.sphere(f"heart_balloon_{i}", 180), *mat), x=bx, y=-40, z=bz)
            parts.append(balloon)

        for i, (rx_pos, rz_pos, mat) in enumerate([
            (-520, 960, RED), (520, 960, PINK), (0, 1320, WHITE),
        ]):
            rose = s3d.at(s3d.material(s3d.sphere(f"heart_rose_{i}", 110), *mat), x=rx_pos, y=-60, z=rz_pos)
            parts.append(rose)

    return s3d.assembly("val_heart_arch_photo_backdrop", *parts)
