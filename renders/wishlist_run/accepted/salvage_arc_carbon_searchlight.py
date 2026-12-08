"""Vintage 1940s carbon-arc trailer searchlight drum on wheeled yoke cradle."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583E")
STEEL = ("brushed_steel", "#969CA2")
LENS = ("light", "#FFF8E4")
RUBBER = ("rubber", "#222426")


def build():
    parts = []
    # Wheeled trailer base (840 x 780 x 120 at z=0)
    trailer_base = s3d.at(s3d.material(s3d.box("trailer_chassis", 840, 780, 120), *OLIVE), z=0)
    parts.append(trailer_base)
    for side, wx in [("left", -340), ("right", 340)]:
        with s3d.facets(12):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_wheel_{side}", 160, 60), *RUBBER),
                x=wx,
                y=0,
                z=80,
                ry=90,
            )
            parts.append(wheel)

    # Twin yoke uprights (z=120..760)
    for side, sx in [("left", -360), ("right", 360)]:
        yoke_arm = s3d.at(s3d.material(s3d.box(f"yoke_upright_{side}", 60, 120, 640), *OLIVE), x=sx, z=120)
        parts.append(yoke_arm)

    # 620 mm brushed_steel drum (z=760..1380) + finned rear vent stack (z=1380..1520)
    with s3d.facets(20):
        drum = s3d.at(s3d.material(s3d.cylinder("searchlight_drum", 620, 620), *STEEL), z=760)
        parts.append(drum)

    with s3d.facets(12):
        vent_stack = s3d.at(s3d.material(s3d.cylinder("rear_vent_stack", 220, 140), *STEEL), y=180, z=1380)
        parts.append(vent_stack)

    # Front lens protruding forward (-Y)
    with s3d.facets(20):
        lens = s3d.at(
            s3d.material(s3d.cylinder("front_arc_lens", 540, 60), *LENS),
            y=-300,
            z=1070,
            rx=90,
        )
        parts.append(lens)

    return s3d.assembly("salvage_arc_carbon_searchlight", *parts)
