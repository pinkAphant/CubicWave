"""880x440x380 mm ported dual 12-inch trunk subwoofer box seated at z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#383C42")
RUBBER = ("rubber", "#1E2024")
DARK = ("painted_metal", "#24282E")


def build():
    parts = []
    # Carpeted MDF enclosure (880 x 440 x 380)
    parts.append(s3d.at(s3d.material(s3d.box("sub_box_outer", 880, 440, 380), *FABRIC), z=0))

    # Two 12-inch woofer cones on front face (-Y)
    with s3d.facets(14):
        for i, wx in enumerate((-220, 220)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"woofer_ring_{i}", 280, 24), *RUBBER), x=wx, y=-212, z=190, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"woofer_cone_{i}", 220, 28), *DARK), x=wx, y=-214, z=190, rx=90))

    # Slot bass port on front face
    parts.append(s3d.at(s3d.material(s3d.box("slot_bass_port", 240, 24, 60), *DARK), x=0, y=-218, z=40))

    return s3d.assembly("audio_twin_12_subwoofer_box", *parts)
