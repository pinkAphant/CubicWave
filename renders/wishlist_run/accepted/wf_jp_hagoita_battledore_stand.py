"""Decorative silk-padded wooden hagoita battledore on stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
SILK = ("fabric", "#E0287A")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        # Stand base seated at z=0
        stand_base = s3d.at(s3d.material(s3d.cylinder("stand_base", 140, 24), *OAK), z=0)
        stand_post = s3d.at(s3d.material(s3d.cylinder("stand_post", 28, 120), *OAK), z=24)
        parts.extend([stand_base, stand_post])

        # Oak paddle (320 x 240 x 476)
        paddle = s3d.at(s3d.material(s3d.box("oak_paddle", 320, 240, 24), *OAK), z=144)
        parts.append(paddle)

        # Silk-padded relief kabuki portrait
        relief = s3d.at(s3d.material(s3d.box("kabuki_relief", 220, 160, 16), *SILK), z=168)
        parts.append(relief)

        # Gold crest detail
        crest = s3d.at(s3d.material(s3d.box("gold_crest", 80, 80, 12), *GOLD), z=184)
        parts.append(crest)

    return s3d.assembly("wf_jp_hagoita_battledore_stand", *parts)
