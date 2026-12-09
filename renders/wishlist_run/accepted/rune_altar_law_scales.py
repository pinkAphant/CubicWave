"""Law Rune Altar with marble plinth, Ionic columns, brass scales, and blue crest."""
import sand3d as s3d

MARBLE = ("marble", "#E8E6DE")
BRASS = ("brass", "#D8A84E")
RUNE = ("light", "#4298FF")


def build():
    parts = []
    # Stepped temple plinth (1250 x 1150 x 240)
    step_1 = s3d.at(s3d.material(s3d.box("plinth_step_1", 1250, 1150, 120), *MARBLE), z=0)
    step_2 = s3d.at(s3d.material(s3d.box("plinth_step_2", 1080, 980, 120), *MARBLE), z=120)
    parts.extend([step_1, step_2])

    # Twin fluted Ionic columns (z=240..1240)
    with s3d.facets(8):
        for side, cx in [("left", -420), ("right", 420)]:
            col_base = s3d.at(s3d.material(s3d.cylinder(f"ionic_base_{side}", 180, 60), *MARBLE), x=cx, y=80, z=240)
            col_shaft = s3d.at(s3d.material(s3d.cylinder(f"ionic_shaft_{side}", 130, 880), *MARBLE), x=cx, y=80, z=300)
            col_cap = s3d.at(s3d.material(s3d.box(f"ionic_cap_{side}", 200, 180, 60), *MARBLE), x=cx, y=80, z=1180)
            parts.extend([col_base, col_shaft, col_cap])

    # Central altar block & brass balance scales (z=240..1580)
    altar_block = s3d.at(s3d.material(s3d.box("altar_block", 460, 380, 480), *MARBLE), y=40, z=240)
    scale_post = s3d.at(s3d.material(s3d.box("scale_post", 60, 60, 620), *BRASS), y=40, z=720)
    scale_beam = s3d.at(s3d.material(s3d.box("scale_beam", 560, 44, 44), *BRASS), y=40, z=1280)
    parts.extend([altar_block, scale_post, scale_beam])

    with s3d.facets(8):
        for side, sx in [("left", -240), ("right", 240)]:
            pan = s3d.at(s3d.material(s3d.cylinder(f"scale_pan_{side}", 140, 30), *BRASS), x=sx, y=40, z=1040)
            parts.append(pan)

    # Glowing blue law-rune crest at z=1340..1580
    crest_stem = s3d.at(s3d.material(s3d.box("rune_crest_stem", 44, 44, 120), *RUNE), y=40, z=1340)
    crest_gem = s3d.at(s3d.material(s3d.box("rune_crest_gem", 160, 44, 120), *RUNE), y=40, z=1460)
    parts.extend([crest_stem, crest_gem])

    return s3d.assembly("rune_altar_law_scales", *parts)
