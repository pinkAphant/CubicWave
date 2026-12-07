"""Retro 1980s mango-sunset cassette boombox with twin recessed speaker cones, EQ sliders, carry handle, and flip-open deck door."""
import sand3d as s3d

W, D, H = 640, 180, 320

MANGO = ("glossy_plastic", "#F5A623")
CORAL = ("painted_metal", "#E5593F")
DARK = ("plastic", "#26282E")
CHROME = ("chrome", "#D4DBE2")
GLASS = ("glass", "#FFE3B3")
LEAF = ("leaf", "#2E7D4F")


def build():
    parts = []
    # Main boombox body with twin circular speaker recesses & central tape bay
    body = s3d.box("boombox_chassis", W, D, H)
    tape_bay = s3d.at(s3d.box("tape_bay_cavity", 150, 40, 110), y=-D // 2 + 20, z=90)
    with s3d.facets(12):
        spk_cut_l = s3d.at(
            s3d.cylinder("speaker_recess_l", 180, 30),
            x=-200, y=-D // 2 + 15, z=70, rx=90,
        )
        spk_cut_r = s3d.at(
            s3d.cylinder("speaker_recess_r", 180, 30),
            x=200, y=-D // 2 + 15, z=70, rx=90,
        )
    body = s3d.cut(body, tape_bay, spk_cut_l, spk_cut_r)
    s3d.material(body, *MANGO)
    s3d.at(body, z=0)
    parts.append(body)

    # Speaker cones & chrome rings inside recesses
    with s3d.facets(12):
        for tag, sx in (("l", -200), ("r", 200)):
            ring = s3d.at(
                s3d.material(s3d.torus(f"speaker_ring_{tag}", 176, 18), *CHROME),
                x=sx, y=-D // 2 + 2, z=70, rx=90,
            )
            cone = s3d.at(
                s3d.material(s3d.cylinder(f"speaker_cone_{tag}", 156, 22), *DARK),
                x=sx, y=-D // 2 + 16, z=82, rx=90,
            )
            dustcap = s3d.at(
                s3d.material(s3d.sphere(f"speaker_dustcap_{tag}", 56), *CORAL),
                x=sx, y=-D // 2 + 8, z=132,
            )
            parts.extend([ring, cone, dustcap])

    # Top carry handle uprights + crossbar
    for tag, hx in (("l", -210), ("r", 210)):
        upright = s3d.at(
            s3d.material(s3d.box(f"handle_upright_{tag}", 28, 36, 60), *CHROME),
            x=hx, z=H,
        )
        parts.append(upright)
    handle_bar = s3d.at(
        s3d.material(s3d.box("carry_handle_bar", 448, 36, 28), *CORAL),
        z=H + 60,
    )
    parts.append(handle_bar)

    # Upper tuning dial strip & rotary knobs seated flush into front face
    tuner_bar = s3d.at(
        s3d.material(s3d.box("tuner_display_strip", 340, 14, 44), *DARK),
        y=-D // 2 - 7, z=248,
    )
    parts.append(tuner_bar)
    with s3d.facets(10):
        for i, kx in enumerate((-240, 240)):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"rotary_knob_{i}", 42, 24), *CHROME),
                x=kx, y=-D // 2 + 8, z=248, rx=90,
            )
            parts.append(knob)

    # EQ slider buttons
    for i in range(5):
        eq = s3d.at(
            s3d.material(s3d.box(f"eq_slider_{i}", 16, 16, 22), *LEAF),
            x=-60 + i * 30, y=-D // 2 - 8, z=214,
        )
        parts.append(eq)

    # Telescopic antenna
    with s3d.facets(8):
        ant = s3d.at(
            s3d.material(s3d.cylinder("telescopic_antenna", 14, 280), *CHROME),
            x=260, y=50, z=H,
        )
        parts.append(ant)

    # Articulated flip-open cassette deck door
    door_frame = s3d.at(
        s3d.material(s3d.box("cassette_door_frame", 160, 18, 120), *CORAL),
        y=-D // 2 - 9, z=85,
    )
    door_pane = s3d.at(
        s3d.material(s3d.box("cassette_door_pane", 120, 8, 80), *GLASS),
        y=-D // 2 - 16, z=105,
    )
    door_grp = s3d.group("cassette_door_group", door_frame, door_pane)
    s3d.joint(
        "cassette_deck_hinge",
        door_grp,
        on=s3d.bbox(body, "-Y-Z"),
        kind="revolute",
        axis="-X",
        range=(0, 55),
    )
    parts.append(door_grp)

    return s3d.assembly("mng_retro_cassette_boombox", *parts)
