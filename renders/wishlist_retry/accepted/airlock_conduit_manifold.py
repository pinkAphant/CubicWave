"""Bulkhead armored cable & pipe penetration manifold with four conduits and two junction boxes."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
CONDUIT = ("brushed_steel", "#969CA2")
RED = ("painted_metal", "#B82E26")


def build():
    parts = []
    # Armored backing plate seated at z=0 (920 x 240 x 1280)
    plate = s3d.at(s3d.material(s3d.box("manifold_backing_plate", 920, 240, 1280), *STEEL), z=0)
    parts.append(plate)

    # Four parallel brushed_steel conduit pipes protruding forward (-Y)
    with s3d.facets(10):
        for i, cx in enumerate((-330, -110, 110, 330)):
            pipe = s3d.at(
                s3d.material(s3d.cylinder(f"conduit_pipe_{i}", 64, 220), *CONDUIT),
                x=cx, y=-80, z=640, rx=90,
            )
            parts.append(pipe)

    # Two red junction boxes mounted on the plate face
    for i, jx in enumerate((-220, 220)):
        jbox = s3d.at(
            s3d.material(s3d.box(f"junction_box_{i}", 180, 120, 260), *RED),
            x=jx, y=-160, z=900,
        )
        parts.append(jbox)

    # Shutoff handwheels on junction boxes
    with s3d.facets(8):
        for i, jx in enumerate((-220, 220)):
            wheel = s3d.at(
                s3d.material(s3d.torus(f"handwheel_{i}", 110, 18), *CONDUIT),
                x=jx, y=-220, z=1030, rx=90,
            )
            parts.append(wheel)

    return s3d.assembly("airlock_conduit_manifold", *parts)
