"""inst_audio_mixer_8ch — 8-channel analog mixer, sloped panel, EQ knobs, faders, VU meters."""
import sand3d as s3d

BODY = ("painted_metal", "#2A2E35")
TEAL = ("glossy_plastic", "#2E8C85")
OCHRE = ("glossy_plastic", "#C8922E")
CRIMSON = ("glossy_plastic", "#A83240")
WHITE = ("glossy_plastic", "#F2F2EE")
AMBER = ("light", "#FFD470")
BLACK = ("rubber", "#1C1F24")
STEEL = ("steel", "#8B9096")

SLOPE = 0.208          # panel top rises 0.208 mm per +y mm
TOP0 = 81.7            # panel top surface z at y=0


def build():
    parts = []
    body = s3d.at(s3d.material(s3d.box("mixer_body", 460, 380, 60), *BODY), z=0)
    panel = s3d.box("sloped_panel", 440, 360, 12)
    panel = s3d.at(s3d.material(panel, *BODY), z=70, rx=12)
    parts += [body, panel]
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"rubber_end_bumper_{sx}", 8, 360, 110), *BLACK),
                            x=sx * 228, z=5))
    parts.append(s3d.at(s3d.material(s3d.box("xlr_jack_bar", 420, 26, 14), *STEEL),
                        y=150, z=100))
    with s3d.facets(6):
        for i in range(8):
            x = -175 + i * 50
            for k, col in enumerate((TEAL, OCHRE)):
                y = 40 - k * 40
                parts.append(s3d.material(s3d.at(s3d.cylinder(f"eq_knob_{i}_{k}", 20, 16),
                                                 x=x, y=y, z=TOP0 + SLOPE * y - 3), *col))
            parts.append(s3d.material(s3d.at(s3d.box(f"fader_cap_{i}", 30, 24, 10),
                                             x=x, y=-100, z=TOP0 - 20.8 - 3), *WHITE))
        for i, x in enumerate((-150, 150)):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"master_knob_{i}", 26, 18),
                                             x=x, y=100, z=TOP0 + 20.8 - 3), *CRIMSON))
    for i, x in enumerate((-110, 110)):
        parts.append(s3d.at(s3d.material(s3d.box(f"vu_bezel_{i}", 110, 12, 40), *BLACK),
                            x=x, y=160, z=77, rx=12))
        parts.append(s3d.at(s3d.material(s3d.box(f"vu_screen_{i}", 96, 4, 26), *AMBER),
                            x=x, y=148.5, z=77, rx=12))
    return s3d.assembly("inst_audio_mixer_8ch", *parts)
