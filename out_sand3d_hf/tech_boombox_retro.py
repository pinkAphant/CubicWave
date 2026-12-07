"""Chunky 1980s portable stereo boombox with dual woofers, tuner dial, and cassette door."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4C9CF")
CHARCOAL = ("plastic", "#262A30")
CHROME = ("chrome", "#DCE2E8")
AMBER = ("light", "#F5C35A")


def build():
    body = s3d.at(s3d.material(s3d.box("boombox_body", 520, 140, 236), *CHARCOAL), y=10, z=0)
    trim_top = s3d.at(s3d.material(s3d.box("top_steel_deck", 512, 132, 16), *STEEL), y=10, z=224)
    tuner_dial = s3d.at(s3d.material(s3d.box("amber_tuner_dial", 148, 14, 42), *AMBER), y=-58, z=166)
    parts = [body, trim_top, tuner_dial]

    with s3d.facets(12):
        for side, wx in [("l", -168), ("r", 168)]:
            ring = s3d.at(s3d.material(s3d.tube(f"woofer_ring_{side}", 170, 134, 22), *CHROME), x=wx, y=-58, z=114, rx=90)
            cone = s3d.at(s3d.material(s3d.cylinder(f"woofer_cone_{side}", 132, 14), *CHARCOAL), x=wx, y=-60, z=114, rx=90)
            parts.extend([ring, cone])

    h_post_l = s3d.at(s3d.material(s3d.box("handle_post_l", 24, 24, 40), *STEEL), x=-160, y=10, z=236)
    h_post_r = s3d.at(s3d.material(s3d.box("handle_post_r", 24, 24, 40), *STEEL), x=160, y=10, z=236)
    h_bar = s3d.at(s3d.material(s3d.box("carry_handle_bar", 344, 28, 18), *CHARCOAL), y=10, z=272)
    parts.extend([h_post_l, h_post_r, h_bar])

    for i in range(4):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"transport_btn_{i}", 18, 22, 12), *CHROME), x=-45 + i * 30, y=-24, z=236)
        )

    with s3d.facets(8):
        ant = s3d.at(s3d.material(s3d.cylinder("chrome_antenna", 10, 220), *CHROME), x=-120, y=64, z=232, ry=80)
        parts.append(ant)

    cassette_door = s3d.at(s3d.material(s3d.box("cassette_tape_door", 136, 16, 92), *STEEL), y=-62, z=44)
    s3d.joint("cassette_door_hinge", cassette_door, on=s3d.bbox(body, "-Y-Z"), kind="revolute", axis="X", range=(-55, 0))

    return s3d.assembly("tech_boombox_retro", *parts, cassette_door)
