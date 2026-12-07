"""Upright media-shelf row of 8 chunky retro VHS video cassette boxes."""
import sand3d as s3d

SHELF = ("plastic", "#23262A")
SPINE = ("plastic", "#1B1E22")
COLORS = [
    ("vhs_red", ("plastic", "#C9342C"), 184),
    ("vhs_teal", ("plastic", "#2A8C82"), 172),
    ("vhs_yellow", ("plastic", "#E5B83B"), 178),
    ("vhs_purple", ("plastic", "#6D4299"), 168),
    ("vhs_white", ("plastic", "#EAE6DC"), 180),
    ("vhs_navy", ("plastic", "#26467A"), 174),
    ("vhs_orange", ("plastic", "#DE6B28"), 166),
    ("vhs_charcoal", ("plastic", "#3A3E45"), 176),
]


def build():
    # Slim shelf base rail at z=0 so 8 spaced VHS boxes form one open-shelf assembly
    base = s3d.at(
        s3d.material(s3d.box("shelf_base_rail", 240, 120, 12), *SHELF),
        y=0,
        z=0,
    )
    parts = [base]

    for i, (name, mat, h) in enumerate(COLORS):
        x_pos = -105 + i * 30
        sleeve = s3d.at(
            s3d.material(s3d.box(name, 18, 92, h), *mat),
            x=x_pos,
            y=6,
            z=12,
        )
        spine = s3d.at(
            s3d.material(s3d.box(f"{name}_spine", 12, 12, h - 16), *SPINE),
            x=x_pos,
            y=-46,
            z=20,
        )
        parts.extend([sleeve, spine])

    return s3d.assembly("tech_vhs_row_shelf", *parts)
