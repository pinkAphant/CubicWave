"""Stylized low-poly midway height-giraffe gauge with graduated ruler bar."""
import sand3d as s3d

PINE = ("pine", "#E8B820")
CREAM = ("painted_metal", "#F2EDE2")
DARK = ("painted_metal", "#2B2D30")


def build():
    parts = []
    # Faceted giraffe cutout stand seated at z=0
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("giraffe_base", 240, 40), *DARK), x=-120, z=0)
        legs = s3d.at(s3d.material(s3d.box("giraffe_legs", 120, 120, 620), *PINE), x=-120, z=40)
        body = s3d.at(s3d.material(s3d.box("giraffe_body", 320, 140, 220), *PINE), x=-120, z=620)
        neck = s3d.at(s3d.material(s3d.box("giraffe_neck", 110, 110, 680), *PINE), x=-200, z=760, ry=-12)
        head = s3d.at(s3d.material(s3d.box("giraffe_head", 180, 110, 120), *PINE), x=-280, z=1400)
        parts.extend([base, legs, body, neck, head])

    # Graduated height ruler bar
    ruler = s3d.at(s3d.material(s3d.box("height_ruler_bar", 60, 60, 1950), *CREAM), x=180, z=0)
    parts.append(ruler)
    for i in range(1, 10):
        tick = s3d.at(
            s3d.material(s3d.box(f"ruler_tick_{i}", 120, 24, 16), *DARK),
            x=220, z=i * 180,
        )
        parts.append(tick)

    return s3d.assembly("ev_midway_signage_height_giraffe_gauge", *parts)
