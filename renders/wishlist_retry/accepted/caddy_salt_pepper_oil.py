"""Wire chrome cruet rack seated at z=0 holding two salt/pepper shakers and two oil/vinegar bottles."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#D8EEF4")
OIL = ("glass", "#3A6838")
VINEGAR = ("glass", "#5A2828")


def build():
    parts = []
    # Wire chrome rack base frame at z=0..12
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 170, 140, 12), *CHROME), z=0))
    # 4 corner posts
    for i, (px, py) in enumerate(((-76, -61), (76, -61), (-76, 61), (76, 61))):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{i}", 12, 12, 198), *CHROME), x=px, y=py, z=12))

    with s3d.facets(10):
        # Two salt/pepper shakers (front)
        for i, sx in enumerate((-42, 42)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shaker_{i}", 46, 108), *GLASS), x=sx, y=-34, z=12))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shaker_cap_{i}", 46, 18), *CHROME), x=sx, y=-34, z=120))
        # Two oil/vinegar bottles (back)
        for i, (bx, mat) in enumerate(((-42, OIL), (42, VINEGAR))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_{i}", 46, 118), *mat), x=bx, y=34, z=12))
            parts.append(s3d.at(s3d.material(s3d.cone(f"bottle_neck_{i}", 46, 44, d2=18), *mat), x=bx, y=34, z=130))

    return s3d.assembly("caddy_salt_pepper_oil", *parts)
