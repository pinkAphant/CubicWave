"""Carved drinking horn on wrought-iron cradle seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E8DFC8")
BRASS = ("brass", "#D6A84A")
STEEL = ("steel", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        # Wrought-iron tripod cradle seated at z=0
        for i, (lx, ly) in enumerate([(-75, -45), (75, -45), (0, 75)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cradle_leg_{i}", 18, 110), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cradle_ring", 150, 16), *STEEL), z=100))

        # Curved ceramic horn body
        horn = s3d.material(s3d.cone("horn_body", 76, 220, d2=24), *CERAMIC)
        parts.append(s3d.at(horn, x=-20, z=116, ry=78))

        # Brass rim band at the wide end
        rim = s3d.material(s3d.tube("brass_rim", 108, 84, 24), *BRASS)
        parts.append(s3d.at(rim, x=92, z=172, ry=78))

    return s3d.assembly("wf_carnival_viking_drinking_horn", *parts)
