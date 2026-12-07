"""Pair of cream marble stepped geometric L-bookends clamping 5 upright books."""
import sand3d as s3d

MARBLE = ("marble", "#E8E3D9")
CREAM = ("plastic", "#F2ECE0")
BOOKS = [
    ("navy", ("fabric", "#253E66"), 38, 172, 248),
    ("burgundy", ("fabric", "#7A242D"), 42, 176, 256),
    ("ochre", ("fabric", "#C98F32"), 34, 164, 230),
    ("forest", ("fabric", "#2B5E44"), 40, 170, 244),
    ("charcoal", ("fabric", "#363A40"), 38, 168, 238),
]


def build():
    parts = []
    # 5 books total width = 38+42+34+40+38 = 192 mm (-96..+96)
    cx = -96
    for name, mat, w, d, h in BOOKS:
        x = cx + w // 2
        cover = s3d.at(s3d.material(s3d.box(f"{name}_cover", w, d, h), *mat), x=x, z=0)
        pages = s3d.at(
            s3d.material(s3d.box(f"{name}_pages", w - 12, d - 12, h - 14), *CREAM),
            x=x, y=8, z=7,
        )
        parts.extend([cover, pages])
        cx += w

    # Left & right stepped geometric L-bookends flanking -96..+96 out to -160..+160 (320 mm)
    for side, sign in [("left", -1), ("right", 1)]:
        # Vertical inner wall (24 mm thick, flush against books at +-96)
        wall = s3d.at(
            s3d.material(s3d.box(f"bookend_{side}_wall", 24, 160, 176), *MARBLE),
            x=sign * 108, z=0,
        )
        # Stepped outer block
        step = s3d.at(
            s3d.material(s3d.box(f"bookend_{side}_step", 24, 160, 104), *MARBLE),
            x=sign * 132, z=0,
        )
        # Outer foot reaching +-160
        foot = s3d.at(
            s3d.material(s3d.box(f"bookend_{side}_foot", 16, 160, 42), *MARBLE),
            x=sign * 152, z=0,
        )
        parts.extend([wall, step, foot])

    return s3d.assembly("desk_bookends_pair_loaded", *parts)
