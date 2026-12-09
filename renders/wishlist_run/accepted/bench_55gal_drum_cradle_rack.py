"""Horizontal 55-gallon oil-drum tipping cradle with wheeled frame and brass spigot."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
RED = ("painted_metal", "#C82824")
BRASS = ("brass", "#D4A83C")
STEEL = ("steel", "#34383E")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Wheeled steel frame seated at z=0 (680 x 920 x 740)
    for sx in (-320, 320):
        for sy in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.box(f"caster_{sx}_{sy}", 40, 40, 80), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_base", 680, 920, 40), *BLUE), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_arm_l", 40, 920, 120), *BLUE), x=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_arm_r", 40, 920, 120), *BLUE), x=320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_l", 36, 36, 540), *BLUE), x=-320, y=442, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_r", 36, 36, 540), *BLUE), x=320, y=442, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("push_handle", 680, 36, 36), *BLUE), y=442, z=660))

    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oil_drum", 572, 880), *RED), x=0, y=440, z=454, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_spigot", 24, 60), *BRASS), x=0, y=-440, z=454, rx=90))
    return s3d.assembly("bench_55gal_drum_cradle_rack", *parts)
