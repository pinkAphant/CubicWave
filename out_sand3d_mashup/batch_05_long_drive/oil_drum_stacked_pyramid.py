"""Pyramid stack of three horizontal weathered 200L oil drums held by timber chocks (920x1240x1080 mm)."""
import sand3d as s3d

DRUM_A = ("painted_metal", "#8C3626")
DRUM_B = ("painted_metal", "#385A6E")
DRUM_C = ("steel", "#6D462C")
PINE = ("pine", "#8A6D4A")


def build():
    parts = []
    # Timber wedge chocks on ground
    for cy in (-610, 610):
        parts.append(s3d.at(s3d.material(s3d.box(f"chock_{cy}", 880, 75, 75), *PINE), y=cy, z=0))
    with s3d.facets(20):
        # Bottom two drums
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_1", 572, 875), *DRUM_A), x=-438, y=-300, z=286, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_2", 572, 875), *DRUM_B), x=-438, y=300, z=286, ry=90))
        # Top cradled drum
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_3", 572, 875), *DRUM_C), x=-438, y=0, z=780, ry=90))
    asm = s3d.assembly("oil_drum_stacked_pyramid", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
