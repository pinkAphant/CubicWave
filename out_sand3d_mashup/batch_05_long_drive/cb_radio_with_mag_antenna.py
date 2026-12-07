"""Mobile CB transceiver paired with a black magnetic-mount roof whip antenna assembly (320x230x480 mm)."""
import sand3d as s3d

BLACK = ("painted_metal", "#222528")
CHROME = ("chrome", "#CFD6DC")
LED = ("light", "#44DD66")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cb_box", 185, 215, 62), *BLACK), x=-60, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("display", 46, 8, 24), *LED), x=-95, y=-109, z=24))
    with s3d.facets(16):
        # Magnetic roof-mount antenna base + loading coil + steel whip
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_base", 115, 26), *BLACK), x=105, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("coil_cone", 58, 64, d2=26), *BLACK), x=105, z=26))
        parts.append(s3d.at(s3d.material(s3d.cylinder("whip", 8, 390), *CHROME), x=105, z=90))
    asm = s3d.assembly("cb_radio_with_mag_antenna", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
