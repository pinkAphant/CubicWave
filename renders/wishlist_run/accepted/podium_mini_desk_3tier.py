"""Three-tier 1st/2nd/3rd miniature desk winners podium."""
import sand3d as s3d

OAK = ("oak", "#B88A56")
BRASS = ("brass", "#D6B04A")
CHROME = ("chrome", "#D4DAE0")
COPPER = ("copper", "#C87A48")


def build():
    parts = []
    # Three tiered oak blocks (168 x 64 x 86 mm)
    parts.append(s3d.at(s3d.material(s3d.box("tier_2nd", 52, 64, 56), *OAK), x=-58, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tier_1st", 52, 64, 86), *OAK), x=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tier_3rd", 52, 64, 36), *OAK), x=58, z=0))

    # Numbered plaques on front face (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("plaque_1st", 28, 10, 22), *BRASS), x=0, y=-28, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("plaque_2nd", 24, 10, 18), *CHROME), x=-58, y=-28, z=26))
    parts.append(s3d.at(s3d.material(s3d.box("plaque_3rd", 24, 10, 18), *COPPER), x=58, y=-28, z=12))

    return s3d.assembly("podium_mini_desk_3tier", *parts)
