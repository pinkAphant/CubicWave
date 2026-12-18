"""80s Vice brushed-steel twin-cassette boombox seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8C949C")
DARK = ("steel", "#282C32")
CHROME = ("chrome", "#C4CCD4")
NEON = ("light", "#FF3E8A")


def build():
    parts = []
    # Main boombox chassis (560 x 180 x 240 mm)
    chassis = s3d.at(s3d.material(s3d.box("boombox_chassis", 560, 180, 240), *STEEL), z=0)
    parts.append(chassis)

    # Twin circular woofers on front face (-Y)
    with s3d.facets(8):
        for wx in (-185, 185):
            woofer = s3d.at(
                s3d.material(s3d.cylinder(f"woofer_{wx}", 130, 20), *DARK),
                x=wx,
                y=-86,
                z=120,
                rx=90,
            )
            parts.append(woofer)

    # Center cassette bay + tuner strip
    cassette = s3d.at(s3d.material(s3d.box("cassette_bay", 140, 22, 90), *DARK), y=-92, z=75)
    tuner = s3d.at(s3d.material(s3d.box("tuner_display", 120, 18, 36), *NEON), y=-92, z=185)
    parts.extend([cassette, tuner])

    # Chrome carry handle on top (+Z = 240..320)
    for hx in (-160, 160):
        post = s3d.at(s3d.material(s3d.box(f"handle_post_{hx}", 24, 24, 56), *CHROME), x=hx, z=240)
        parts.append(post)
    handle_bar = s3d.at(s3d.material(s3d.box("handle_bar", 344, 28, 24), *CHROME), z=296)
    parts.append(handle_bar)

    # Telescoping chrome antenna on top-right (+X)
    with s3d.facets(6):
        ant_base = s3d.at(
            s3d.material(s3d.cylinder("antenna_base", 24, 24), *DARK),
            x=230,
            y=40,
            z=240,
        )
        ant_rod = s3d.at(
            s3d.material(s3d.cylinder("antenna_rod", 10, 220), *CHROME),
            x=230,
            y=40,
            z=264,
        )
        parts.extend([ant_base, ant_rod])

    return s3d.assembly("audio_boombox_bar_shelf", *parts)
