"""Classic 1980s chrome-trim portable stereo boombox."""
import sand3d as s3d

PLASTIC = ("plastic", "#2A2E36")
CHROME = ("chrome", "#DCE2E8")
DARK = ("plastic", "#14161A")
RED = ("light", "#FF595E")
CYAN = ("light", "#4CC9F0")


def build():
    parts = []
    # Main boombox body (560 x 160 x 240 at z=0)
    body = s3d.at(s3d.material(s3d.box("boombox_body", 560, 160, 240), *PLASTIC), z=0)
    parts.append(body)

    # Twin chrome woofer rings on front (-Y)
    with s3d.facets(12):
        for side, wx in [("left", -190), ("right", 190)]:
            ring = s3d.at(
                s3d.material(s3d.tube(f"woofer_ring_{side}", 148, 116, 20), *CHROME),
                x=wx,
                y=-76,
                z=120,
                rx=90,
            )
            cone = s3d.at(
                s3d.material(s3d.cylinder(f"woofer_cone_{side}", 114, 14), *DARK),
                x=wx,
                y=-72,
                z=120,
                rx=90,
            )
            parts.extend([ring, cone])

    # Center cassette door + glowing EQ bars
    cassette = s3d.at(s3d.material(s3d.box("cassette_door", 140, 16, 96), *DARK), x=0, y=-82, z=36)
    parts.append(cassette)
    for i in range(4):
        eq = s3d.at(
            s3d.material(s3d.box(f"eq_bar_{i}", 18, 12, 24 + i * 8), *(RED if i % 2 == 0 else CYAN)),
            x=-42 + i * 28,
            y=-84,
            z=150,
        )
        parts.append(eq)

    # Top carry handle (z = 240..320)
    for side, hx in [("left", -180), ("right", 180)]:
        post = s3d.at(s3d.material(s3d.box(f"handle_post_{side}", 24, 32, 64), *CHROME), x=hx, y=0, z=240)
        parts.append(post)
    handle_bar = s3d.at(s3d.material(s3d.box("handle_bar", 384, 32, 18), *CHROME), x=0, y=0, z=302)
    parts.append(handle_bar)

    # Telescoping whip antenna on top-right
    with s3d.facets(8):
        ant_base = s3d.at(
            s3d.material(s3d.cylinder("antenna_base", 24, 24), *CHROME),
            x=230,
            y=40,
            z=240,
        )
        ant_rod = s3d.at(
            s3d.material(s3d.cylinder("antenna_rod", 8, 220), *CHROME),
            x=230,
            y=40,
            z=260,
        )
        parts.extend([ant_base, ant_rod])

    return s3d.assembly("hobby_boombox_ghetto_blaster", *parts)
