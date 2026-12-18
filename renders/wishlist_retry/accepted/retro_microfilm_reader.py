"""Library microfilm/microfiche viewer terminal with twin film reels."""
import sand3d as s3d

METAL = ("painted_metal", "#5A6268")
SCREEN = ("light", "#D8EEF4")
GLASS = ("glass", "#CDE4EA")
DARK = ("painted_metal", "#2A2E33")

WIDTH = 480
DEPTH = 560
HEIGHT = 620


def build():
    parts = []
    # Lower console base (z=0..340)
    base = s3d.at(s3d.material(s3d.box("console_base", WIDTH, DEPTH, 340), *METAL), z=0)
    parts.append(base)

    # Lower glass fiche carriage (z=340..410)
    carriage = s3d.at(s3d.material(s3d.box("fiche_carriage", 360, 220, 70), *GLASS), y=-120, z=340)
    parts.append(carriage)

    # Upper flared-hood projector housing (z=410..620)
    hood = s3d.at(s3d.material(s3d.box("projector_hood", 420, 320, 210), *METAL), y=60, z=410)
    parts.append(hood)

    # Angled back-lit screen on front face of hood
    screen = s3d.at(s3d.material(s3d.box("backlit_screen", 340, 20, 140), *SCREEN), y=-106, z=440)
    parts.append(screen)

    # Twin film-reel spindles on top (z=620)
    with s3d.facets(14):
        for side, rx in [("left", -130), ("right", 130)]:
            reel = s3d.at(s3d.material(s3d.cylinder(f"film_reel_{side}", 120, 24), *DARK), x=rx, y=60, z=620)
            parts.append(reel)

    return s3d.assembly("retro_microfilm_reader", *parts)
