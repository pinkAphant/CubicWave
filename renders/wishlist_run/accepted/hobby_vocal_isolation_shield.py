"""Curved tabletop acoustic vocal reflection shield with desktop mic."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#C8D0D8")
FOAM = ("foam", "#32363E")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    # Curved acoustic reflection shield arc (hollowed U-channel)
    outer_arc = s3d.extrude("shield_outer_arc", s3d.polygon(12, 420), 340)
    inner_arc = s3d.at(s3d.extrude("shield_inner_cut", s3d.polygon(12, 396), 344), z=-2)
    half_cut = s3d.at(s3d.box("shield_half_cut", 440, 220, 344), y=-110)
    shield = s3d.cut(outer_arc, inner_arc, half_cut)
    parts.append(s3d.material(shield, *ALUMINIUM))

    # Inner acoustic foam wedge liner
    liner = s3d.at(s3d.box("foam_liner", 360, 24, 300), y=176, z=20)
    parts.append(s3d.material(liner, *FOAM))

    # Central dynamic mic on desktop stand
    with s3d.facets(8):
        base = s3d.at(s3d.cylinder("mic_stand_base", 110, 16), y=-40)
        stem = s3d.at(s3d.cylinder("mic_stand_stem", 16, 140), y=-40, z=16)
        mic = s3d.at(s3d.cylinder("dynamic_mic", 44, 110), y=-40, z=156)
        parts.extend([
            s3d.material(base, *STEEL),
            s3d.material(stem, *STEEL),
            s3d.material(mic, *ALUMINIUM),
        ])

    return s3d.assembly("hobby_vocal_isolation_shield", *parts)
