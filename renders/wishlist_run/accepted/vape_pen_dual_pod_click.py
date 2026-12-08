"""Twin-chamber switchable pod vape seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#3C4654")
GLASS = ("glass", "#CDE8F0")
PLASTIC = ("plastic", "#202327")
LED = ("light", "#FF4D6D")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_chamber_a", 16, 76), *ALU), x=-8, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_chamber_b", 16, 76), *ALU), x=8, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("juice_window_a", 10, 34), *GLASS), x=-8, z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("juice_window_b", 10, 34), *GLASS), x=8, z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("split_mouthpiece_a", 14, 16), *PLASTIC), x=-8, z=76))
        parts.append(s3d.at(s3d.material(s3d.cylinder("split_mouthpiece_b", 14, 16), *PLASTIC), x=8, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("selector_slider", 10, 10, 18), *PLASTIC), x=0, y=-11, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("fire_led", 6, 6, 6), *LED), x=0, y=11, z=52))
    return s3d.assembly("vape_pen_dual_pod_click", *parts)
