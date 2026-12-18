"""Lilypad Garden Fountain Basin 1320x1320x760 mm seated at z=0: octagonal rock pool rim filled with water, floating leaf lilypads, and central lotus spout."""
import sand3d as s3d

ROCK = ("rock", "#7A7E7C")
WATER = ("water", "#3898B8")
LEAF = ("leaf", "#3C9442")
LOTUS = ("leaf", "#D86A98")


def build():
    parts = []
    with s3d.facets(8):
        rim = s3d.at(s3d.tube("pool_rim", 1320, 1080, 320), z=0)
        parts.append(s3d.material(rim, *ROCK))
        water = s3d.at(s3d.cylinder("pool_water", 1080, 220), z=60)
        parts.append(s3d.material(water, *WATER))
        for i, (lx, ly) in enumerate(((-300, -180), (280, 220), (60, -320))):
            pad = s3d.at(s3d.cylinder(f"lilypad_{i}", 260, 24), x=lx, y=ly, z=280)
            parts.append(s3d.material(pad, *LEAF))
        with s3d.facets(10):
            spout = s3d.at(s3d.cone("lotus_spout", 220, 420, d2=90), z=280)
            parts.append(s3d.material(spout, *ROCK))
            bud = s3d.at(s3d.sphere("lotus_bud", 150), z=610)
            parts.append(s3d.material(bud, *LOTUS))
    return s3d.assembly("druid_lilypad_fountain", *parts)
