"""Stylized low-poly boxing corner steps podium with 3 treads and padded handrail."""
import sand3d as s3d

STEEL = ("steel", "#3A4048")
RED = ("painted_metal", "#C82820")
GRIP = ("rubber", "#22252A")


def build():
    parts = []
    # 3-tread ring-access stairs (880 x 1150 x 1080)
    for i in range(3):
        ty = -360 + i * 360
        tread = s3d.at(
            s3d.material(s3d.box(f"step_tread_{i}", 880, 360, 120 + i * 120), *STEEL),
            y=ty,
            z=0,
        )
        grip = s3d.at(
            s3d.material(s3d.box(f"step_grip_{i}", 820, 320, 16), *GRIP),
            y=ty,
            z=120 + i * 120,
        )
        parts.extend([tread, grip])

    # Padded corner handrail posts + top rail at z=1080
    with s3d.facets(8):
        for sx in (-400, 400):
            post = s3d.at(
                s3d.material(s3d.cylinder(f"rail_post_{sx}", 48, 720), *STEEL),
                x=sx,
                y=380,
                z=360,
            )
            parts.append(post)

        top_rail = s3d.at(
            s3d.material(s3d.cylinder("corner_handrail", 56, 880), *RED),
            x=-440,
            y=380,
            z=1052,
            ry=90,
        )
        parts.append(top_rail)

    return s3d.assembly("ev_podium_boxing_corner_steps", *parts)
