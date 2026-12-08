"""Open-frame vector CRT test-bench monitor with exposed tube neck and yoke."""
import sand3d as s3d

STEEL = ("steel", "#52565C")
GLASS = ("glass", "#CDE4EA")
COPPER = ("copper", "#C67B48")
VECTOR = ("light", "#88EEFF")

W, D, H = 440, 480, 420


def build():
    parts = []
    # Skeletal steel cage chassis (open front/back)
    for sx in (-208, 208):
        for sy in (-228, 228):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 24, 24, H), *STEEL), x=sx, y=sy, z=0))
    for z in (0, H - 24):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_f_{z}", W, 24, 24), *STEEL), y=-228, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_b_{z}", W, 24, 24), *STEEL), y=228, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_l_{z}", 24, D - 48, 24), *STEEL), x=-208, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_r_{z}", 24, D - 48, 24), *STEEL), x=208, z=z))

    # Bare conical picture tube neck + copper deflection yoke + glowing vector screen
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cone("tube_neck", 110, 160, d2=260), *GLASS), y=120, z=210, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("deflection_yoke", 220, 64), *COPPER), y=100, z=210, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vector_screen", 280, 16), *VECTOR), y=-120, z=210, rx=90))
    return s3d.assembly("crt_vector_arcade_test", *parts)
