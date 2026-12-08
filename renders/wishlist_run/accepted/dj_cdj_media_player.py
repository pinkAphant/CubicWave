"""Club `plastic` (#22252a) digital media player deck seated at z=0 with large `chrome` (#b8c0c8) jog wheel, `light` (#50e4ff) waveform screen, and cue buttons."""
import sand3d as s3d

PLASTIC = ("plastic", "#22252A")
CHROME = ("chrome", "#B8C0C8")
CYAN = ("light", "#50E4FF")
AMBER = ("light", "#FFAA2B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("deck_body", 320, 240, 48), *PLASTIC), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("jog_wheel", 140, 24), *CHROME), x=-80, y=-10, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("waveform_screen", 120, 70, 12), *CYAN), x=60, y=-20, z=48))
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"cue_btn_{i}", 24, 24, 16), *(AMBER if i == 0 else CHROME)), x=20 + i * 36, y=70, z=48))
    return s3d.assembly("dj_cdj_media_player", *parts)
