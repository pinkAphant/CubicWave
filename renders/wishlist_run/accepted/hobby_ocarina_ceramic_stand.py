"""Cobalt-blue 12-hole sweet-potato ceramic ocarina on clear acrylic display stand."""
import sand3d as s3d

CERAMIC = ("ceramic", "#2357A8")
GLASS = ("glass", "#E6F4FA")


def build():
    parts = []
    with s3d.facets(8):
        # Clear acrylic display cradle seated at z=0
        base = s3d.at(s3d.material(s3d.box("acrylic_display_base", 160, 105, 12), *GLASS), z=0)
        cradle_l = s3d.at(s3d.material(s3d.box("acrylic_cradle_l", 16, 48, 36), *GLASS), x=-48, z=12)
        cradle_r = s3d.at(s3d.material(s3d.box("acrylic_cradle_r", 16, 48, 36), *GLASS), x=48, z=12)
        parts.extend([base, cradle_l, cradle_r])

        # Teardrop ceramic ocarina body (140 x 84 x 62)
        body = s3d.at(s3d.material(s3d.sphere("ocarina_body", 84), *CERAMIC), x=-10, z=22)
        mouthpiece = s3d.at(s3d.material(s3d.cylinder("ocarina_mouthpiece", 22, 36), *CERAMIC), x=-74, z=54, ry=90)
        parts.extend([body, mouthpiece])

        # 12 finger holes (6 on top, 6 on bottom)
        for i in range(6):
            hx = -34 + i * 14
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"finger_hole_top_{i}", 10, 10), *CERAMIC), x=hx, y=0, z=96))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"finger_hole_bot_{i}", 10, 10), *CERAMIC), x=hx, y=0, z=14))

    return s3d.assembly("hobby_ocarina_ceramic_stand", *parts)
