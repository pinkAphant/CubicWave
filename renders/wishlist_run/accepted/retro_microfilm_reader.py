"""Library microfilm/microfiche viewer terminal seated at z=0."""
import sand3d as s3d

METAL = ("painted_metal", "#5A6268")
SCREEN = ("light", "#D8EEF4")
GLASS = ("glass", "#CDE4EA")
CHROME = ("chrome", "#C8D0D6")


def build():
    parts = []
    # Flared-hood projector console (480 x 560 x 620)
    base = s3d.at(s3d.material(s3d.box("console_base", 480, 560, 220), *METAL), z=0)
    hood = s3d.at(s3d.material(s3d.box("projector_hood", 460, 420, 400), *METAL), y=60, z=220)
    parts.extend([base, hood])

    # Angled back-lit screen
    screen = s3d.at(s3d.material(s3d.box("backlit_screen", 380, 24, 280), *SCREEN), y=-156, z=280, rx=-12)
    # Lower glass fiche carriage
    carriage = s3d.at(s3d.material(s3d.box("fiche_carriage", 320, 180, 24), *GLASS), y=-220, z=220)
    parts.extend([screen, carriage])

    # Twin film-reel spindles on top
    with s3d.facets(14):
        for i, rx in enumerate((-130, 130)):
            reel = s3d.at(s3d.material(s3d.cylinder(f"film_reel_{i}", 140, 24), *CHROME), x=rx, y=60, z=620)
            parts.append(reel)

    return s3d.assembly("retro_microfilm_reader", *parts)
