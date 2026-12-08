"""druid_sunflower_sun_shrine — 960x880x1560 mm druid sunflower sundial shrine.

Carved rock sundial pedestal flanked by two tall leaf stalks topped with golden
light flower discs (s3d.facets(10)).
"""
import sand3d as s3d

ROCK = ("rock", "#848278")
LEAF = ("leaf", "#448e3c")
GOLD = ("light", "#ffd838")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "shrine_body",
    "mass_kg": {"shrine_body": 220.0},
    "root_extras": {"propRole": "druid_sun_shrine", "socketType": "shrine", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(10):
        # carved rock sundial pedestal
        plinth = s3d.at(s3d.material(s3d.box("shrine_body", 960, 880, 220), *ROCK), z=0)
        parts.append(plinth)
        pedestal = s3d.at(s3d.material(s3d.box("pedestal", 560, 520, 560), *ROCK), z=220)
        parts.append(pedestal)
        dial = s3d.at(s3d.material(s3d.cylinder("sundial_dial", 420, 60), *ROCK), z=780)
        parts.append(dial)
        gnomon = s3d.at(s3d.material(s3d.cone("gnomon", 120, 260, d2=20), *ROCK), z=840)
        parts.append(gnomon)
        # two flanking tall leaf stalks with golden flower discs
        for i, sx in enumerate((-1, 1)):
            stalk = s3d.at(s3d.material(s3d.cylinder(f"stalk_{i}", 90, 1180), *LEAF), x=sx * 380, z=220)
            parts.append(stalk)
            with s3d.facets(8):
                disc = s3d.at(s3d.material(s3d.cylinder(f"flower_disc_{i}", 300, 60), *GOLD),
                              x=sx * 380, y=-30, z=1400, rx=90)
            parts.append(disc)
    return s3d.assembly("druid_sunflower_sun_shrine", *parts)
