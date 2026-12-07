"""Tall 48-inch red cast-iron Hi-Lift ratcheting off-road farm jack with climbing nose (240x320x1240 mm)."""
import sand3d as s3d

HI_RED = ("painted_metal", "#B82A24")
BLACK = ("steel", "#282B30")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("base_plate", 180, 145, 22), *BLACK))
    # Tall perforated steel I-beam spine
    parts.append(s3d.at(s3d.material(s3d.box("main_beam", 42, 68, 1215), *HI_RED), z=22))
    parts.append(s3d.at(s3d.material(s3d.box("top_clamp", 62, 115, 52), *BLACK), y=-22, z=1185))
    # Ratcheting climbing runner + lifting nose + upright handle
    parts.append(s3d.at(s3d.material(s3d.box("runner_body", 88, 125, 195), *HI_RED), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("lift_nose", 72, 155, 42), *HI_RED), y=-105, z=360))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_bar", 28, 780), *BLACK), y=85, z=420, rx=-8))
    asm = s3d.assembly("garage_jack_hilift_offroad", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
