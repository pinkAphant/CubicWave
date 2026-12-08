"""Wall-mount walnut key bar with four brass J-hooks and two key rings."""
import sand3d as s3d

WALNUT = ("walnut", "#6B4628")
BRASS = ("brass", "#D6B04A")


def build():
    parts = []
    # Beveled walnut bar seated flush at z=0
    bar = s3d.at(s3d.material(s3d.box("walnut_key_bar", 220, 18, 58), *WALNUT), z=0)
    parts.append(bar)

    # Four brass J-hooks protruding forward (-Y)
    with s3d.facets(6):
        for i, hx in enumerate((-75, -25, 25, 75)):
            arm = s3d.at(s3d.material(s3d.cylinder(f"j_hook_arm_{i}", 10, 24), *BRASS), x=hx, y=-9, z=16, rx=90)
            lip = s3d.at(s3d.material(s3d.cylinder(f"j_hook_lip_{i}", 10, 16), *BRASS), x=hx, y=-26, z=16)
            parts.extend([arm, lip])

        # Two hanging key rings seated on the J-hook arms
        for i, hx in enumerate((-75, 25)):
            ring = s3d.at(s3d.material(s3d.torus(f"key_ring_{i}", 28, 6), *BRASS), x=hx, y=-22, z=2, rx=90)
            parts.append(ring)

    return s3d.assembly("key_rack_magnetic_wood", *parts)
