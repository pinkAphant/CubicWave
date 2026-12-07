"""Illuminated turquoise-capped Ocean Drive marina walkway bollard (320x320x960mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2B3038")
ACC = ("light", "#38E8FF")
TRIM = ("chrome", "#CFD6DC")
ROPE = ("fabric", "#C8A97E")
STEEL = ("steel", "#262A30")


def build():
    parts = []
    # Illuminated modern marina walkway bollard with glowing ring
    parts.append(s3d.material(s3d.cylinder("flange_1", 320, 44), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("shaft_2", 210, 740), *BODY), z=44))
    parts.append(s3d.at(s3d.material(s3d.cylinder("glow_lens_3", 200, 120), *ACC), z=784))
    parts.append(s3d.at(s3d.material(s3d.dome("top_cap_4", 220, 64), *BODY), z=904))
    return s3d.assembly("yacht_bollard_neon_walkway", *parts)
