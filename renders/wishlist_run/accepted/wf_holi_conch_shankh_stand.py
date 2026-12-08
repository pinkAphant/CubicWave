"""Sacred white conch shell shankh on brass cradle seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4EFE6")
BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate([(-48, -32), (48, -32), (0, 48)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_leg_{i}", 22, 48), *BRASS), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_cradle", 110, 24), *BRASS), z=44))
        # Conch shell built from stacked rings (axis along X, resting on cradle)
        for i, (rx, d) in enumerate([(0, 108), (34, 92), (64, 70), (88, 46), (106, 22)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"conch_ring_{i}", d, 22), *CERAMIC), x=rx, z=110, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("conch_tip", 24, 26, d2=10), *CERAMIC), x=106, z=110, ry=90))
    asm = s3d.assembly("wf_holi_conch_shankh_stand", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
