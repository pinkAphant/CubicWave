"""Classical sitar on carved wooden display stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
IVORY = ("ceramic", "#F2EAD8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(10):
        # Carved wooden display stand seated at z=0
        stand_base = s3d.at(s3d.material(s3d.box("stand_base", 420, 380, 44), *OAK), z=0)
        stand_post = s3d.at(s3d.material(s3d.box("stand_post", 90, 90, 320), *OAK), z=44)
        parts.extend([stand_base, stand_post])

        # Gourd body + long neck + tuning pegbox (z=364..1180)
        gourd = s3d.at(s3d.material(s3d.sphere("sitar_gourd", 340), *OAK), z=364)
        soundboard = s3d.at(s3d.material(s3d.box("sitar_soundboard", 280, 24, 280), *IVORY), y=-162, z=420)
        neck = s3d.at(s3d.material(s3d.box("sitar_neck", 76, 48, 620), *OAK), z=560)
        pegbox = s3d.at(s3d.material(s3d.box("sitar_pegbox", 64, 44, 140), *OAK), z=1040)
        parts.extend([gourd, soundboard, neck, pegbox])

        # Ivory fret inlays + brass tuning pegs
        for i in range(6):
            fret = s3d.at(s3d.material(s3d.box(f"ivory_fret_{i}", 84, 14, 14), *IVORY), y=-28, z=620 + i * 72)
            parts.append(fret)
        for i in range(4):
            peg = s3d.at(s3d.material(s3d.box(f"brass_peg_{i}", 96, 18, 18), *BRASS), y=-26, z=1070 + i * 28)
            parts.append(peg)

    return s3d.assembly("wf_holi_sitar_instrument_stand", *parts)
