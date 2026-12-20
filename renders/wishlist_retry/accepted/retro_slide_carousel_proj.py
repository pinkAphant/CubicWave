"""Kodak-style 35mm slide carousel projector seated at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#2C3035")
DARK = ("plastic", "#202224")
GLASS = ("glass", "#CDE4EA")


def build():
    parts = []
    # Square projector body (200 x 200 x 180)
    body = s3d.at(s3d.material(s3d.box("projector_body", 200, 200, 180), *PLASTIC), z=0)
    parts.append(body)

    # Protruding zoom lens barrel + glass lens on -Y front
    with s3d.facets(12):
        barrel = s3d.at(s3d.material(s3d.cylinder("zoom_lens_barrel", 68, 90), *DARK), y=-96, z=90, rx=90)
        lens = s3d.at(s3d.material(s3d.cylinder("lens_glass", 52, 14), *GLASS), y=-182, z=90, rx=90)
        parts.extend([barrel, lens])

    # Top circular 80-slide rotary carousel tray (290 dia x 60 mm -> total Z = 240)
    with s3d.facets(18):
        tray = s3d.at(s3d.material(s3d.cylinder("rotary_carousel_tray", 290, 60), *DARK), z=180)
        parts.append(tray)

    return s3d.assembly("retro_slide_carousel_proj", *parts)
