"""Wide UFO-dome glass rig bubbler with glowing diffuser ring and angled mouthpiece."""
import sand3d as s3d

GLASS = ("glass", "#D8EEF4")
GLOW = ("light", "#58E0FF")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    with s3d.facets(8):
        # Wide glass saucer base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("ufo_wide_base", 164, 48), *GLASS), z=0)
        # Glowing cyan diffuser ring inside base
        ring = s3d.at(s3d.material(s3d.torus("ufo_glow_ring", 118, 16), *GLOW), z=48)
        # Wide glass UFO dome
        dome = s3d.at(s3d.material(s3d.dome("ufo_wide_dome", 148, 110), *GLASS), z=48)
        # Angled chrome mouthpiece tube
        mouth = s3d.at(s3d.material(s3d.tube("ufo_mouthpiece", 24, 16, 110), *CHROME), x=36, z=110, ry=38)
        parts.extend([base, ring, dome, mouth])
    return s3d.assembly("bubbler_ufo_wide", *parts)
