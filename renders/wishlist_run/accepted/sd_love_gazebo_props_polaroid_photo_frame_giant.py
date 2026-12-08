"""Giant Polaroid-style wedding photo-booth frame stand with silk roses."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
FABRIC = ("fabric", "#F4A8C8")
BRASS = ("brass", "#D4A23E")

WIDTH = 1280
DEPTH = 320
HEIGHT = 1680


def build():
    parts = []
    # Weighted pine feet at z=0..60
    for side, fx in [("left", -520), ("right", 520)]:
        foot = s3d.at(
            s3d.material(s3d.box(f"weighted_foot_{side}", 240, DEPTH, 60), *PINE),
            x=fx,
            z=0,
        )
        parts.append(foot)

    # Outer Polaroid frame (1280 x 1680, 120 mm border, 1040 x 1240 opening)
    frame_outer = s3d.at(
        s3d.material(s3d.box("polaroid_frame_outer", WIDTH, 120, HEIGHT - 60), *PINE),
        z=60,
    )
    frame_cut = s3d.at(
        s3d.box("polaroid_frame_cut", 1040, 160, 1240),
        z=220,
    )
    frame = s3d.cut(frame_outer, frame_cut)
    parts.append(frame)

    # Brass corner accents on front face (y = -60)
    for corner, cx, cz in [
        ("bl", -580, 100),
        ("br", 580, 100),
        ("tl", -580, 1620),
        ("tr", 580, 1620),
    ]:
        accent = s3d.at(
            s3d.material(s3d.box(f"brass_corner_{corner}", 120, 20, 120), *BRASS),
            x=cx,
            y=-60,
            z=cz,
        )
        parts.append(accent)

    # Silk rose clusters on top-left and top-right corners
    with s3d.facets(6):
        for side, rx in [("left", -520), ("right", 520)]:
            for idx, (dx, dz) in enumerate([(-40, 0), (40, 20), (0, 60)]):
                rose = s3d.at(
                    s3d.material(s3d.sphere(f"silk_rose_{side}_{idx}", 110), *FABRIC),
                    x=rx + dx,
                    y=-40,
                    z=HEIGHT - 110 + dz,
                )
                parts.append(rose)

    return s3d.assembly("sd_love_gazebo_props_polaroid_photo_frame_giant", *parts)
