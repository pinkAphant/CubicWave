"""Retro 1970s ducktail decklid spoiler seated at z=0."""
import sand3d as s3d

PAINT = ("painted_metal", "#C83428")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Rubber base gasket seated at z=0
    gasket = s3d.at(s3d.material(s3d.box("ducktail_gasket", 1420, 240, 14), *RUBBER), z=0)
    parts.append(gasket)

    # Swept-up ducktail curved lip wing (z=14..160)
    with s3d.facets(10):
        wing = s3d.at(
            s3d.material(s3d.extrude("ducktail_wing", s3d.ellipse(1420, 240), 146), *PAINT),
            z=14,
        )
        parts.append(wing)

    return s3d.assembly("mod_ducktail_rear_spoiler", *parts)
