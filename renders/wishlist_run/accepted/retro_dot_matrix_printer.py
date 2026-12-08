"""Wide-carriage 1980s dot-matrix tractor-feed printer seated at z=0."""
import sand3d as s3d

BEIGE = ("plastic", "#d4ccc0")
SMOKE = ("glass", "#586066")
PAPER = ("plastic", "#e8e4da")
DARK = ("plastic", "#2a2d32")


def build():
    parts = []
    # Stepped lower chassis (480 x 380 x 110 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("printer_chassis", 480, 380, 110), *BEIGE), z=0)
    parts.append(chassis)

    # Upper sloped/stepped housing (z=110..185)
    upper = s3d.at(s3d.material(s3d.box("printer_upper_housing", 460, 340, 75), *BEIGE), y=10, z=110)
    parts.append(upper)

    # Smoke-tinted acoustic cover on top (z=140..185)
    cover = s3d.at(s3d.material(s3d.box("acoustic_cover", 420, 260, 45), *SMOKE), y=20, z=140)
    parts.append(cover)

    # Continuous fanfold paper stack feeding out the back (+Y)
    paper_in = s3d.at(s3d.material(s3d.box("fanfold_paper_in", 240, 120, 16), *PAPER), y=120, z=110)
    paper_out = s3d.at(s3d.material(s3d.box("fanfold_paper_out", 240, 140, 16), *PAPER), y=-220, z=110)
    parts.extend([paper_in, paper_out])

    # Side line-feed knob (>=10 mm thick)
    with s3d.facets(10):
        knob = s3d.at(s3d.material(s3d.cylinder("line_feed_knob", 44, 24), *DARK), x=-240, y=-60, z=60, ry=90)
        parts.append(knob)

    return s3d.assembly("retro_dot_matrix_printer", *parts)
