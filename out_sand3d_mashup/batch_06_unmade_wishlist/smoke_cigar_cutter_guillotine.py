"""Double-blade stainless guillotine cigar cutter with twin finger rings (94x44x10 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#D0D6DC")
DARK = ("painted_metal", "#23262C")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("cutter_frame", 42, 42, 8), *DARK), 2),
        s3d.at(s3d.material(s3d.box("blade_edge", 24, 24, 3), *STEEL), z=2),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.torus("ring_l", 34, 8), *STEEL), x=-32, z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("ring_r", 34, 8), *STEEL), x=32, z=0))
    return s3d.assembly("smoke_cigar_cutter_guillotine", *parts)
