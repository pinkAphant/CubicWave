"""Naval/air-traffic hooded CRT scope with deep rubber visor and twin range knobs."""
import sand3d as s3d

METAL = ("painted_metal", "#384452")
RUBBER = ("rubber", "#202224")
PHOSPHOR = ("light", "#55ee77")
BRASS = ("brass", "#c49a42")


def build():
    parts = []
    # Base console (460 x 560 x 280)
    parts.append(s3d.at(s3d.material(s3d.box("console_base", 460, 560, 280), *METAL), z=0))
    # Angled upper hood (z=280..520)
    parts.append(s3d.at(s3d.material(s3d.box("console_hood", 460, 560, 240), *METAL), z=280))

    # Deep rubber viewing visor on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("rubber_visor", 340, 56, 180), *RUBBER), y=-290, z=320))

    # Circular phosphor screen on front (-Y)
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("phosphor_screen", 220, 16), *PHOSPHOR), y=-276, z=400, rx=90))
        # Twin brass range knobs on front (-Y)
        parts.append(s3d.at(s3d.material(s3d.cylinder("range_knob_l", 44, 28), *BRASS), x=-140, y=-282, z=310, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("range_knob_r", 44, 28), *BRASS), x=140, y=-282, z=310, rx=90))

    return s3d.assembly("crt_curved_hood_radar", *parts)
