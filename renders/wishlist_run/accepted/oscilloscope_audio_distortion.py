"""Analog audio distortion & dB meter with illuminated VU meter and XLR jacks."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9EA4AA")
DARK = ("painted_metal", "#23262A")
VU_AMBER = ("light", "#FFE499")
KNOB = ("plastic", "#1E2024")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Brushed steel faceplate chassis (340 x 310 x 165)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_body", 340, 310, 155), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 332, 302, 10), *DARK), z=155))

    # Wide illuminated VU meter window
    parts.append(s3d.at(s3d.material(s3d.box("vu_bezel", 240, 18, 96), *DARK), x=-24, y=-156, z=44))
    parts.append(s3d.at(s3d.material(s3d.box("vu_glow", 220, 10, 76), *VU_AMBER), x=-24, y=-158, z=54))

    # Step attenuator knob & XLR input jacks
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("attenuator_knob", 48, 28), *KNOB), x=118, y=-152, z=96, rx=90))
        for jx in (-110, -50):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"xlr_jack_{jx}", 34, 16), *CHROME), x=jx, y=-152, z=22, rx=90))

    return s3d.assembly("oscilloscope_audio_distortion", *parts)
