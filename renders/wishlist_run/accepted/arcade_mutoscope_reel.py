"""Vintage cast-iron penny-arcade mutoscope viewer seated at z=0."""
import sand3d as s3d

CAST_IRON = ("painted_metal", "#8C3428")
BRASS = ("brass", "#C49C42")
DARK_IRON = ("painted_metal", "#222428")


def build():
    parts = []
    # Cast-iron pedestal base (480 x 520 x 120 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mutoscope_base", 480, 520, 120), *CAST_IRON), z=0))
    # Main cabinet body (440 x 480 x 1040 at z=120)
    parts.append(s3d.at(s3d.material(s3d.box("mutoscope_cabinet", 440, 480, 1040), *CAST_IRON), z=120))
    # Brass viewing hood & eyepiece (460 x 220 x 260 at z=920, y=-240)
    parts.append(s3d.at(s3d.material(s3d.box("brass_viewing_hood", 460, 220, 260), *BRASS), y=-240, z=920))
    # Side hand crank on +X (x=220..240, y=0, z=680)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hand_crank_shaft", 24, 60), *DARK_IRON), x=220, z=680, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hand_crank_knob", 44, 44), *DARK_IRON), x=260, z=680, ry=90))
    asm = s3d.assembly("arcade_mutoscope_reel", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
