"""Cylindrical rotary nose-hair trimmer with protective foil tip seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2E323A")
CHROME = ("chrome", "#D6DCE2")
BLUE = ("painted_metal", "#3888D4")


def build():
    with s3d.facets(18):
        body = s3d.at(s3d.material(s3d.cylinder("trimmer_body", 32, 108), *STEEL), z=0)
        foil = s3d.at(s3d.material(s3d.cylinder("chrome_foil_tip", 32, 30), *CHROME), z=108)
    switch = s3d.at(s3d.material(s3d.box("slide_switch", 10, 10, 22), *BLUE), y=-13, z=48)
    return s3d.assembly("trimmer_nose_cyl", body, foil, switch)
