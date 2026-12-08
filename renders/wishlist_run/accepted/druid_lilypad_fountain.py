"""Lilypad Garden Fountain Basin 1320x1320x760 mm seated at z=0."""
import sand3d as s3d

ROCK = ("rock", "#7A7E7C")
WATER = ("water", "#3898B8")
LEAF = ("leaf", "#3C9442")
LOTUS = ("bark", "#C46A88")


def build():
    parts = []
    with s3d.facets(8):
        rim = s3d.at(s3d.tube("oct_pool_rim", 1320, 1120, 260), z=0)
        parts.append(s3d.material(rim, *ROCK))
        water = s3d.at(s3d.cylinder("pool_water", 1120, 200), z=40)
        parts.append(s3d.material(water, *WATER))
        for i, (lx, ly) in enumerate([(-320, 120), (280, -220), (60, 340)]):
            pad = s3d.at(s3d.cylinder(f"lilypad_{i}", 240, 24), x=lx, y=ly, z=236)
            parts.append(s3d.material(pad, *LEAF))
        spout = s3d.at(s3d.cone("lotus_spout", 220, 420, d2=90), z=240)
        parts.append(s3d.material(spout, *LOTUS))
        bud = s3d.at(s3d.sphere("lotus_bud", 140), z=620)
        parts.append(s3d.material(bud, *LOTUS))
    return s3d.assembly("druid_lilypad_fountain", *parts)
