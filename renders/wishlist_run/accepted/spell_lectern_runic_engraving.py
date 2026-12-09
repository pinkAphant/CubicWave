"""Runic Tablet Engraving Bench 1100x680x960 mm seated at z=0: heavy oak trestle bench holding an inclined rock rune tablet, steel chisels, and mallet (s3d.facets(8))."""
import sand3d as s3d

OAK = ("oak", "#785032")
ROCK = ("rock", "#7A8088")
STEEL = ("steel", "#3A4048")


def build():
    parts = []
    # Heavy oak trestle bench (1100 x 680 x 420)
    for sx in (-460, 460):
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_{sx}", 90, 620, 380), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1100, 680, 50), *OAK), z=380))

    # Inclined rock rune tablet on a carved oak cradle
    parts.append(s3d.at(s3d.material(s3d.box("tablet_cradle", 560, 220, 60), *OAK), y=40, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("rune_tablet", 520, 90, 480), *ROCK), y=60, z=480, rx=-18))

    # Steel chisels and mallet resting on the bench
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chisel_1", 24, 220), *STEEL), x=340, y=-180, z=442, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chisel_2", 24, 220), *STEEL), x=340, y=-120, z=442, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_handle", 26, 260), *OAK), x=-340, y=-160, z=443, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_head", 90, 140), *STEEL), x=-470, y=-160, z=445, ry=90))

    return s3d.assembly("spell_lectern_runic_engraving", *parts)
