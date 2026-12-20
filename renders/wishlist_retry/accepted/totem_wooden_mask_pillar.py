"""Four-Mask Shaman Pillar 520x520x1980 mm seated at z=0: walnut square post mounting four directional painted tribal masks."""
import sand3d as s3d

WALNUT = ("walnut", "#523420")
RED = ("painted_metal", "#D84828")
BLUE = ("painted_metal", "#2888B8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillar_base", 520, 120), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("square_post", 240, 240, 1620), *WALNUT), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillar_cap", 320, 80), *WALNUT), z=1740))
        parts.append(s3d.at(s3d.material(s3d.cone("pillar_finial", 220, 160, d2=40), *BRASS), z=1820))

    # Four directional tribal masks mounted on the post faces
    for i, (mx, my, rz, mat) in enumerate(((0, -150, 0, RED), (0, 150, 180, BLUE), (-150, 0, -90, BLUE), (150, 0, 90, RED))):
        parts.append(s3d.at(s3d.material(s3d.box(f"mask_{i}", 200, 60, 260), *mat), x=mx, y=my, z=1100, rz=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"mask_brow_{i}", 220, 40, 40), *BRASS), x=mx, y=my, z=1300, rz=rz))

    return s3d.assembly("totem_wooden_mask_pillar", *parts)
