"""Anodized D-ring carabiner with spring gate and four fanned keys."""
import sand3d as s3d

RED = ("aluminium", "#C94228")
BRASS = ("brass", "#D4AA46")
STEEL = ("steel", "#9AA2AC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("d_ring_spine", 56, 10), *RED), z=5, rz=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spring_gate_bar", 10, 56), *STEEL), x=-28, y=28, z=5, ry=90))
    for i, (mat, y) in enumerate(((BRASS, -18), (STEEL, -6), (BRASS, 6), (STEEL, 18))):
        parts.append(s3d.at(s3d.material(s3d.box("fanned_key_%d" % i, 18, 42, 10), *mat), x=10 + i * 4, y=y, z=0, rz=-12 + i * 8))
    return s3d.assembly("carabiner_edc_keys", *parts)
