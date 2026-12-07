"""Interior stone-and-brick base hearth fireplace with timber mantle and flue 1420x740x2180 mm."""
import sand3d as s3d

BRICK = ("rock", "#864A3A")
MANTLE = ("walnut", "#6A4B32")
IRON = ("steel", "#363A40")
EMBER = ("light", "#FF5E18")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("hearth_slab", 1420, 740, 140), *BRICK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pillar_l", 340, 620, 960), *BRICK), x=-490, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("pillar_r", 340, 620, 960), *BRICK), x=490, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("fire_back", 640, 200, 960), *BRICK), y=210, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("ember_bed", 560, 340, 160), *EMBER), y=-40, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("mantle_beam", 1460, 700, 110), *MANTLE), z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("chimney_breast", 920, 520, 970), *BRICK), y=80, z=1210))
    return s3d.assembly("campfire_brick_fireplace", *parts)
