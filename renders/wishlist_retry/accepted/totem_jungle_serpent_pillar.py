"""Jungle Serpent Coiled Pillar 640x640x2080 mm seated at z=0: rock temple column
encircled by a sculpted moss stone serpent rising to a fanged hood (s3d.facets(10))."""
import sand3d as s3d

ROCK = ("rock", "#686E68")
MOSS = ("moss", "#3A7238")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.at(s3d.cylinder("plinth", 640, 120), z=0), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("column", 320, 1720), z=120), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("capital", 420, 110), z=1840), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.sphere("serpent_head", 240), z=1840), *MOSS))
    with s3d.facets(6):
        for i in range(4):
            parts.append(s3d.material(
                s3d.at(s3d.torus("coil_%d" % i, 420, 90), z=260 + i * 380), *MOSS))
    parts.append(s3d.material(s3d.at(s3d.wedge("hood", 420, 120, 260, top=60), y=120, z=1820), *MOSS))
    return s3d.assembly("totem_jungle_serpent_pillar", *parts)
