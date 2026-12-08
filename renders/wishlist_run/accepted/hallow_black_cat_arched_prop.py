"""Arched-back hissing black cat yard silhouette with emerald eyes."""
import sand3d as s3d

BLACK = ("plastic", "#141619")
EMERALD = ("light", "#4ade80")


def build():
    parts = []
    with s3d.facets(8):
        # Four grounded paws at z=0
        for i, (px, py) in enumerate(((-65, -45), (65, -45), (-65, 45), (65, 45))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cat_paw_{i}", 48, 60), *BLACK), x=px, y=py, z=0))

    # Plump seated body and arched spine
    body = s3d.at(s3d.material(s3d.box("cat_body", 180, 140, 220), *BLACK), z=50)
    arch = s3d.at(s3d.material(s3d.box("cat_arched_spine", 140, 120, 140), *BLACK), y=20, z=220)
    head = s3d.at(s3d.material(s3d.box("cat_head", 130, 110, 110), *BLACK), y=-25, z=310)
    parts.extend([body, arch, head])

    with s3d.facets(8):
        # Pointed ears reaching z=420
        for i, sx in enumerate((-1, 1)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"cat_ear_{i}", 44, 60, d2=8), *BLACK), x=sx * 42, y=-25, z=360))
            # Glowing emerald eyes
            parts.append(s3d.at(s3d.material(s3d.sphere(f"cat_eye_{i}", 22), *EMERALD), x=sx * 32, y=-82, z=365))

        # Upright tail curving up the back
        parts.append(s3d.at(s3d.material(s3d.cylinder("cat_tail_base", 36, 180), *BLACK), y=72, z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cat_tail_tip", 36, 160), *BLACK), y=72, z=220, rx=-20))

    return s3d.assembly("hallow_black_cat_arched_prop", *parts)
