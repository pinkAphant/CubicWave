"""4-into-1 tubular V8 exhaust header seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#8a6e54")


def build():
    parts = []
    # Port flange plate at -Y
    flange = s3d.at(s3d.material(s3d.box("port_flange", 420, 24, 340), *STEEL), y=-348, z=0)
    parts.append(flange)

    # Four sweeping primary pipes merging into collector cone
    with s3d.facets(10):
        for i in range(4):
            x0 = -135 + i * 90
            pts = [
                (x0, -336, 170),
                (x0, -180, 170),
                (x0, -20, 120),
                (x0 * 0.5, 140, 60),
                (0, 260, 40),
            ]
            pipe = s3d.wire(f"primary_pipe_{i}", pts, 48)
            parts.append(s3d.material(pipe, *STEEL))

        # Collector cone + tailpipe
        with s3d.facets(10):
            cone = s3d.at(s3d.material(s3d.cone("collector_cone", 180, 220, d2=90), *STEEL), y=260, z=40, rx=-90)
            tail = s3d.at(s3d.material(s3d.tube("tailpipe", 76, 60, 240), *STEEL), y=480, z=40, rx=-90)
            parts.extend([cone, tail])

    return s3d.assembly("part_longtube_exhaust_header", *parts)
