"""Ported dual 12-inch trunk subwoofer box seated at z=0."""
import sand3d as s3d

CARPET = ("fabric", "#383C42")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#23262A")


def build():
    parts = []
    # Carpeted MDF enclosure (880 x 440 x 380)
    parts.append(s3d.at(s3d.material(s3d.box("sub_enclosure", 880, 440, 380), *CARPET), z=0))
    # Two 12-inch woofer cones on front face (-Y)
    with s3d.facets(14):
        for i, wx in enumerate((-220, 220)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"woofer_surround_{i}", 290, 18), *RUBBER), x=wx, y=-212, z=190, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"woofer_cone_{i}", 230, 24), *STEEL), x=wx, y=-218, z=190, rx=90))
    # Slot bass port on front face
    parts.append(s3d.at(s3d.material(s3d.box("slot_bass_port", 220, 20, 64), *RUBBER), y=-220, z=32))
    return s3d.assembly("audio_twin_12_subwoofer_box", *parts)
