"""Stage rock guitar amplifier half-stack (4x12 cab + 100W tube head)."""
import sand3d as s3d

LEATHER = ("leather", "#222428")
CHARCOAL = ("fabric", "#363A42")
WHITE = ("plastic", "#EDEBE6")
BRASS = ("brass", "#DFB24C")
KNOB = ("plastic", "#1E2024")
AMBER = ("light", "#FF9E2C")


def build():
    parts = []

    # 4x12 angled-baffle speaker enclosure (760 x 380 x 760 mm at z=0..760)
    s_bot = s3d.at(s3d.rect(752, 368), z=0)
    s_mid = s3d.at(s3d.rect(752, 368), z=380)
    s_top = s3d.at(s3d.rect(752, 316), y=26, z=760)
    cab = s3d.material(s3d.loft("speaker_cabinet_4x12", s_bot, s_mid, s_top), *LEATHER)

    grille_bot = s3d.at(
        s3d.material(s3d.box("cab_grille_lower", 696, 14, 332), *CHARCOAL),
        x=0,
        y=-186,
        z=30,
    )
    grille_top = s3d.at(
        s3d.material(s3d.box("cab_grille_upper", 696, 14, 336), *CHARCOAL),
        x=0,
        y=-186,
        z=382,
        rx=-4,
    )
    piping = s3d.at(
        s3d.material(s3d.box("white_piping_trim", 714, 12, 12), *WHITE),
        x=0,
        y=-190,
        z=366,
    )
    parts.extend([cab, grille_bot, grille_top, piping])

    # Side grab pocket handles (stay within x=±380)
    for side, sx in (("left", -1), ("right", 1)):
        handle = s3d.at(
            s3d.material(s3d.box(f"cab_grab_pocket_{side}", 16, 120, 80), *KNOB),
            x=sx * 372,
            y=0,
            z=360,
        )
        parts.append(handle)

    # 100W tube amplifier head at z=760..1072 (handle reaches 1080)
    head_cab = s3d.at(
        s3d.material(s3d.box("amp_head_enclosure", 740, 280, 312), *LEATHER),
        x=0,
        y=20,
        z=760,
    )
    head_grille = s3d.at(
        s3d.material(s3d.box("head_front_grille", 680, 14, 150), *CHARCOAL),
        x=0,
        y=-120,
        z=900,
    )
    brass_panel = s3d.at(
        s3d.material(s3d.box("head_brass_panel", 680, 16, 86), *BRASS),
        x=0,
        y=-122,
        z=792,
    )
    head_handle = s3d.at(
        s3d.material(s3d.box("head_top_handle", 220, 28, 16), *KNOB),
        x=0,
        y=20,
        z=1064,
    )
    parts.extend([head_cab, head_grille, brass_panel, head_handle])

    with s3d.facets(8):
        for i in range(8):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"head_knob_{i}", 24, 18), *KNOB),
                x=-260 + i * 64,
                y=-130,
                z=835,
                rx=90,
            )
            parts.append(knob)

    amber_light = s3d.at(
        s3d.material(s3d.box("amber_power_switch", 24, 16, 30), *AMBER),
        x=265,
        y=-130,
        z=820,
    )
    parts.append(amber_light)

    return s3d.assembly("inst_guitar_amp_halfstack", *parts)
