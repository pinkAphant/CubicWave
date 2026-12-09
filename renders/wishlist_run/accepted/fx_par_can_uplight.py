"""Floor-standing painted_metal LED par-can uplight seated at z=0 on scissor yoke."""
import sand3d as s3d

METAL = ("painted_metal", "#24282E")
LED = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_disc", 220, 24), *METAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("scissor_post", 36, 116), *METAL), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("can_body", 180, 100), *METAL), z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("led_face", 164, 12), *LED), z=228))
    return s3d.assembly("fx_par_can_uplight", *parts)
