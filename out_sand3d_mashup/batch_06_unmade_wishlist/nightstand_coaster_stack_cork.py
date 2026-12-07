"""Brass wire coaster holder cradling four stacked cork and ceramic coasters (110x110x42 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
CORK = ("bark", "#B58352")
CERAMIC = ("ceramic", "#2E5B68")


def build():
    parts = [
        s3d.material(s3d.box("holder_base_x", 108, 10, 6), *BRASS),
        s3d.material(s3d.box("holder_base_y", 10, 108, 6), *BRASS),
        s3d.at(s3d.material(s3d.box("post_1", 6, 6, 40), *BRASS), x=-50, z=0),
        s3d.at(s3d.material(s3d.box("post_2", 6, 6, 40), *BRASS), x=50, z=0),
    ]
    with s3d.facets(12):
        for i in range(4):
            z0 = 6 + i * 8
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cork_{i}", 94, 3), *CORK), z=z0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tile_{i}", 94, 5), *CERAMIC), z=z0 + 3))
    return s3d.assembly("nightstand_coaster_stack_cork", *parts)
