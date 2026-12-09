"""Single-DIN 1980s car cassette stereo with tape slot, knobs, and LCD bar."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
PLASTIC = ("plastic", "#222428")
LCD = ("light", "#48FF78")

W, D, H = 180, 170, 56


def build():
    parts = []
    # Steel cage chassis (180 x 162 x 56)
    chassis = s3d.at(s3d.material(s3d.box("stereo_chassis", 180, 162, 56), *STEEL), y=4, z=0)
    parts.append(chassis)

    # Black plastic faceplate (172 x 10 x 50)
    faceplate = s3d.at(s3d.material(s3d.box("faceplate", 172, 10, 50), *PLASTIC), y=-81, z=3)
    parts.append(faceplate)

    # Tape slot recessed into faceplate
    tape_slot = s3d.at(s3d.material(s3d.box("tape_slot", 76, 6, 22), *PLASTIC), x=-24, y=-84, z=12)
    parts.append(tape_slot)

    # Glowing green LCD frequency bar
    lcd_bar = s3d.at(s3d.material(s3d.box("lcd_freq_bar", 110, 6, 14), *LCD), x=10, y=-84, z=32)
    parts.append(lcd_bar)

    # Rotary knobs (d=20, h=10)
    with s3d.facets(8):
        for kx in (-60, 60):
            knob = s3d.at(s3d.material(s3d.cylinder(f"rotary_knob_{kx}", 20, 10), *PLASTIC), x=kx, y=-86, z=14, rx=90)
            parts.append(knob)

    return s3d.assembly("audio_din_cassette_deck", *parts)
