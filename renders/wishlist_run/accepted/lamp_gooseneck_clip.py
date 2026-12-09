"""lamp_gooseneck_clip — clamp-on flexible gooseneck reading light.

112x185x340 mm. Heavy desk clip with rubber pads, curved chrome hose neck,
conical painted-metal shade with glowing bulb.
"""
import sand3d as s3d

PLASTIC = ("plastic", "#2C3038")
CHROME = ("chrome", "#B8C0C8")
BULB = ("light", "#FFE8B8")
RUBBER = ("rubber", "#1B1E22")


def build():
    parts = []
    # heavy desk clip seated at z=0
    parts.append(s3d.material(
        s3d.at(s3d.box("clip_base", 60, 90, 24), x=0, y=40, z=0), *PLASTIC))
    parts.append(s3d.material(
        s3d.at(s3d.box("clip_jaw", 56, 70, 16), x=0, y=45, z=24), *PLASTIC))
    parts.append(s3d.material(
        s3d.at(s3d.box("clip_pad", 50, 60, 8), x=0, y=45, z=40), *RUBBER))
    # curved chrome hose neck rising from the clip
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.wire("gooseneck_hose", [
                (0, 40, 40), (0, 40, 120), (0, 20, 200),
                (0, -20, 260), (0, -60, 290),
            ], 16), *CHROME))
    # conical shade with glowing bulb
    with s3d.facets(12):
        parts.append(s3d.material(
            s3d.at(s3d.cone("shade_cone", 112, 70, d2=30), x=0, y=-60, z=270),
            *PLASTIC))
        parts.append(s3d.material(
            s3d.at(s3d.sphere("shade_bulb", 34), x=0, y=-60, z=250), *BULB))
    return s3d.assembly("lamp_gooseneck_clip", *parts)
