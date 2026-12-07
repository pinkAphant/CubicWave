"""Retro tropical crimson jukebox with walnut cheeks, brushed-steel speaker grille, glowing light arch, and chrome trim."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3821")
CRIMSON = ("glossy_plastic", "#BD1B3A")
STEEL = ("brushed_steel", "#959CA4")
CHROME = ("chrome", "#D8DCE2")
AMBER = ("light", "#FFBD44")
LIME = ("light", "#75F062")


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("jukebox_plinth", 720, 480, 90), *WALNUT), z=0)
    body = s3d.at(s3d.material(s3d.box("jukebox_body", 680, 440, 1040), *WALNUT), z=90)
    parts.extend([plinth, body])

    # Lower brushed-steel speaker grille with vertical chrome bars
    grille = s3d.at(
        s3d.material(s3d.box("speaker_grille", 460, 20, 420), *STEEL),
        x=0,
        y=-230,
        z=150,
    )
    parts.append(grille)
    for i, gx in enumerate([-160, -80, 0, 80, 160]):
        bar = s3d.at(
            s3d.material(s3d.box(f"grille_chrome_bar_{i}", 18, 22, 404), *CHROME),
            x=gx,
            y=-242,
            z=158,
        )
        parts.append(bar)

    # Crimson selector console & coin bezel
    console = s3d.at(
        s3d.material(s3d.box("selector_console", 520, 44, 150), *CRIMSON),
        x=0,
        y=-234,
        z=610,
    )
    parts.append(console)

    # Glowing amber & lime arch light columns flanking the front
    for side, sx in [("left", -280), ("right", 280)]:
        pilaster = s3d.at(
            s3d.material(s3d.box(f"light_pilaster_{side}", 56, 48, 860), *AMBER),
            x=sx,
            y=-228,
            z=150,
        )
        parts.append(pilaster)

    # Top glowing crimson-and-lime crown arch
    crown = s3d.at(
        s3d.material(s3d.box("crown_arch", 640, 400, 160), *CRIMSON),
        z=1130,
    )
    crown_light = s3d.at(
        s3d.material(s3d.box("crown_light_bar", 420, 32, 90), *LIME),
        x=0,
        y=-204,
        z=1165,
    )
    parts.extend([crown, crown_light])

    with s3d.facets(8):
        for idx, fx in enumerate([-200, -100, 0, 100, 200]):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cone(f"jukebox_spike_{idx}", 34, 62, d2=12), *CHROME),
                    x=fx,
                    y=0,
                    z=1290,
                )
            )

    return s3d.assembly("rmb_crimson_jukebox", *parts)
