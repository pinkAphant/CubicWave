"""Floor-anchored brass bar footrail assembly seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")


def build():
    parts = []
    with s3d.facets(8):
        for i, bx in enumerate((-680, 0, 680)):
            flange = s3d.at(s3d.material(s3d.cylinder(f"foot_flange_{i}", 120, 16), *BRASS), x=bx, y=0, z=0)
            stem = s3d.at(s3d.material(s3d.cylinder(f"foot_stem_{i}", 24, 152), *BRASS), x=bx, y=0, z=16)
            parts.extend([flange, stem])
        rail = s3d.at(s3d.material(s3d.cylinder("foot_rail", 50, 1600), *BRASS), x=-800, y=0, z=155, ry=90)
        parts.append(rail)
    return s3d.assembly("bar_footrail_brass_section", *parts)
