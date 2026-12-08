"""Pumpkin-headed scarecrow on oak cross-post with jack-o'-lantern head."""
import sand3d as s3d

OAK = ("oak", "#63442B")
ROCK = ("rock", "#5D6063")
COAT = ("fabric", "#8B3A24")
STRAW = ("pine", "#CFA754")
PUMPKIN = ("light", "#FF841E")
CARVE = ("rock", "#1E1B18")

WIDTH = 1100
DEPTH = 380
HEIGHT = 1850


def build():
    parts = []
    # Rock base seated at z=0
    with s3d.facets(8):
        rock_base = s3d.at(
            s3d.material(s3d.cylinder("scarecrow_rock_base", 340, 120), *ROCK),
            x=0,
            y=0,
            z=0,
        )
        parts.append(rock_base)

    # Oak vertical post & horizontal crossbar
    post = s3d.at(
        s3d.material(s3d.box("oak_main_post", 90, 90, 1520), *OAK),
        x=0,
        y=0,
        z=120,
    )
    crossbar = s3d.at(
        s3d.material(s3d.box("oak_crossbar", WIDTH, 70, 70), *OAK),
        x=0,
        y=0,
        z=1280,
    )
    parts.extend([post, crossbar])

    # Plaid coat torso (tapered box) + straw cuffs + straw skirt
    torso = s3d.at(
        s3d.material(s3d.box("plaid_coat_torso", 360, 220, 520), *COAT),
        x=0,
        y=0,
        z=820,
    )
    skirt = s3d.at(
        s3d.material(s3d.wedge("straw_coat_skirt", 420, 260, 220, top=180), *COAT),
        x=0,
        y=0,
        z=620,
    )
    parts.extend([torso, skirt])

    for side, sx in [("left", -1), ("right", 1)]:
        cuff = s3d.at(
            s3d.material(s3d.box(f"straw_cuff_{side}", 140, 140, 110), *STRAW),
            x=sx * 480,
            y=0,
            z=1260,
        )
        parts.append(cuff)

    # Jack-o'-lantern head (10-facet sphere) + carved face + stem
    with s3d.facets(10):
        head = s3d.at(
            s3d.material(s3d.sphere("pumpkin_head", 340), *PUMPKIN),
            x=0,
            y=0,
            z=1340,
        )
        stem = s3d.at(
            s3d.material(s3d.cylinder("pumpkin_stem", 48, 110), *OAK),
            x=0,
            y=0,
            z=1660,
        )
        parts.extend([head, stem])

    # Carved dark eye and mouth recesses on front (-Y)
    for side, sx in [("left", -1), ("right", 1)]:
        eye = s3d.at(
            s3d.material(s3d.box(f"pumpkin_eye_{side}", 56, 40, 56), *CARVE),
            x=sx * 70,
            y=-150,
            z=1520,
        )
        parts.append(eye)
    mouth = s3d.at(
        s3d.material(s3d.box("pumpkin_mouth", 140, 40, 44), *CARVE),
        x=0,
        y=-150,
        z=1430,
    )
    parts.append(mouth)

    return s3d.assembly("sd_scarecrow_jack_head_post", *parts)
