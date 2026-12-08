"""Miniature London phone-booth snow lantern with a snowman and roof bulb."""
import sand3d as s3d

WIDTH = 145
DEPTH = 145
HEIGHT = 290
RED = ("painted_metal", "#c92A2A")
GLASS = ("glass", "#E6F4F8")
SNOW = ("snow", "#FAF7F2")
GLOW = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("phone_booth_plinth", 145, 18), *RED), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snow_globe_water", 126, 108), *GLASS), z=18))
        parts.append(s3d.at(s3d.material(s3d.sphere("snowman_body", 62), *SNOW), z=28))
        parts.append(s3d.at(s3d.material(s3d.sphere("snowman_head", 42), *SNOW), z=82))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_bulb_socket", 34, 18), *RED), z=126))
        parts.append(s3d.at(s3d.material(s3d.sphere("roof_bulb", 42), *GLOW), z=144))
        parts.append(s3d.at(s3d.material(s3d.cylinder("phone_booth_crown", 145, 18), *RED), z=186))
        parts.append(s3d.at(s3d.material(s3d.cone("phone_booth_roof", 145, 86, d2=24), *RED), z=204))
    for x in (-61, 61):
        for y in (-61, 61):
            parts.append(s3d.at(s3d.material(s3d.box(f"phone_booth_post_{x}_{y}", 12, 12, 168), *RED), x=x, y=y, z=18))
    return s3d.assembly("xmas_snowball_lantern_arcade", *parts)
