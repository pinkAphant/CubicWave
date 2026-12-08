"""Naval/air-traffic hooded CRT scope with rubber viewing visor and twin range knobs."""
import sand3d as s3d

METAL = ("painted_metal", "#384452")
RUBBER = ("rubber", "#202224")
PHOSPHOR = ("light", "#55ee77")
BRASS = ("brass", "#c49a42")


def build():
    parts = []
    # Base console (460 x 560 x 220)
    parts.append(s3d.at(s3d.material(s3d.box("console_base", 460, 560, 220), *METAL), z=0))
    # Angled upper hood (z=220..520)
    parts.append(s3d.at(s3d.material(s3d.box("hood_upper", 440, 540, 300), *METAL), z=220))
    # Deep rubber viewing visor recessed into front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("rubber_visor", 340, 40, 220), *RUBBER), y=-270, z=260))
    # Circular phosphor screen on front face
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("phosphor_screen", 220, 16), *PHOSPHOR), y=-220, z=370, rx=90))
        # Twin brass range knobs on front lower bezel
        parts.append(s3d.at(s3d.material(s3d.cylinder("range_knob_l", 44, 24), *BRASS), x=-120, y=-280, z=240, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("range_knob_r", 44, 24), *BRASS), x=120, y=-280, z=240, rx=90))
    return s3d.assembly("crt_curved_hood_radar", *parts)
