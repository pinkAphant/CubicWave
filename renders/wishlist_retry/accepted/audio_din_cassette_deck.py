"""Single-DIN 1980s car cassette stereo with tape slot, knobs, and LCD bar."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
DARK = ("plastic", "#222428")
KNOB = ("plastic", "#34383F")
LCD = ("light", "#48FF78")


def build():
    parts = []
    # Single-DIN 180x170x56 mm car cassette stereo
    parts.append(s3d.at(s3d.material(s3d.box("steel_cage", 180, 170, 56), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("faceplate", 172, 12, 48), *DARK), y=-85, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("tape_slot", 96, 8, 18), *DARK), x=-14, y=-90, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("lcd_freq_bar", 92, 8, 12), *LCD), x=-14, y=-90, z=34))
    with s3d.facets(8):
        for kx in (52, 72):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rotary_knob_{kx}", 14, 10), *KNOB), x=kx, y=-86, z=18, rx=90))
    return s3d.assembly("audio_din_cassette_deck", *parts)
