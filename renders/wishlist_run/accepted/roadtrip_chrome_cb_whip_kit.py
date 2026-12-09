"""Spring-base chrome CB whip antenna seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#282C30")
CHROME = ("chrome", "#CFD6DC")
RED = ("plastic", "#D42A2A")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumper_mount", 110, 24), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spring_base", 48, 120), *CHROME), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("whip_taper", 16, 1336, d2=4), *CHROME), z=144))
        parts.append(s3d.at(s3d.material(s3d.cylinder("red_tip", 12, 24), *RED), z=1456))
    return s3d.assembly("roadtrip_chrome_cb_whip_kit", *parts)
