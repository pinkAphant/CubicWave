"""Wraparound bone-conduction sport headset lying flat at z=0."""
import sand3d as s3d

RUBBER = ("rubber", "#2E323A")
ORANGE = ("painted_metal", "#D95B26")


def build():
    parts = []
    # Rear wraparound band seated at z=0
    with s3d.facets(12):
        band = s3d.wire("rear_band", [(-58, 0, 12), (-58, 42, 12), (0, 56, 12), (58, 42, 12), (58, 0, 12)], 12)
        parts.append(s3d.material(band, *RUBBER))
    # Twin cheek transducer pads
    for side, sx in [("left", -58), ("right", 58)]:
        pad = s3d.at(s3d.box(f"transducer_{side}", 22, 34, 16), x=sx, y=-12, z=0)
        parts.append(s3d.material(pad, *ORANGE))
    # Center control pod
    pod = s3d.at(s3d.box("control_pod", 34, 22, 14), y=52, z=0)
    parts.append(s3d.material(pod, *ORANGE))
    return s3d.assembly("headset_bone_conduction", *parts)
