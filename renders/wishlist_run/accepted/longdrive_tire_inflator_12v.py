"""12V portable tire air compressor with carry handle, gauge, and coiled hose."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
RUBBER = ("rubber", "#d89a24")
GAUGE = ("plastic", "#f0f0e8")


def build():
    parts = []
    # Finned motor housing seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("compressor_body", 180, 140, 110), *PLASTIC), z=0))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"cooling_fin_{i}", 180, 12, 12), *PLASTIC), y=-45 + i * 30, z=110))
    # Top carry handle
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_l", 16, 16, 40), *PLASTIC), x=-60, z=122))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_r", 16, 16, 40), *PLASTIC), x=60, z=122))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 140, 20, 16), *PLASTIC), z=150))
    # Analog dial gauge
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_dial", 56, 16), *GAUGE), x=0, y=-70, z=55, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coiled_hose", 64, 48), *RUBBER), x=110, y=0, z=20, ry=90))
    return s3d.assembly("longdrive_tire_inflator_12v", *parts)
