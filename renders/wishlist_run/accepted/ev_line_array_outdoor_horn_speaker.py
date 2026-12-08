"""Weatherproof stadium flare-horn PA speaker on a steel tripod stand."""
import sand3d as s3d

PLASTIC = ("plastic", "#484E54")
STEEL = ("steel", "#383E45")
CONE = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(12):
        # 3-leg steel tripod stand (z=0..420)
        for i, (lx, ly) in enumerate(((-220, -160), (220, -160), (0, 240))):
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 44, 44, 420), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("tripod_hub", 220, 220, 60), *STEEL), z=360))
        # Stadium flare-horn PA speaker (620 x 440 x 500)
        parts.append(s3d.at(s3d.material(s3d.box("horn_body", 620, 440, 500), *PLASTIC), z=420))
        parts.append(s3d.at(s3d.material(s3d.box("horn_flare", 560, 120, 420), *PLASTIC), y=-240, z=460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("horn_throat", 220, 140), *CONE), y=-220, z=670, rx=90))
    return s3d.assembly("ev_line_array_outdoor_horn_speaker", *parts)
