"""Square masonry brick smelter with cast-iron grate and stovepipe 920x880x1680 mm."""
import sand3d as s3d

BRICK = ("rock", "#8F4A3A")
IRON = ("steel", "#35383C")
EMBER = ("light", "#FF5414")
PIPE = ("painted_metal", "#404448")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("brick_base", 920, 880, 160), *BRICK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_body", 840, 800, 740), *BRICK), z=160))
    parts.append(s3d.at(s3d.material(s3d.box("iron_top_plate", 880, 840, 44), *IRON), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("grate_frame", 420, 60, 320), *IRON), y=-410, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("coal_glow", 340, 40, 160), *EMBER), y=-425, z=280))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.tube("stovepipe", 220, 180, 740), *PIPE), y=140, z=940))
    return s3d.assembly("furnace_legacy_brick", *parts)
