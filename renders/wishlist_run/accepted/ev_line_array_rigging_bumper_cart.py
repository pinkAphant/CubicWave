"""Stylized low-poly line-array fly-bar bumper on a rolling transport dolly."""
import sand3d as s3d

STEEL = ("steel", "#3A4048")
DARK = ("steel", "#22262C")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    # Rolling transport dolly base (1120 x 860 x 120 at z=0)
    dolly = s3d.at(s3d.material(s3d.box("transport_dolly_base", 1120, 860, 120), *STEEL), z=0)
    parts.append(dolly)

    # 4 caster wheels (d=120, z=0..120)
    with s3d.facets(8):
        for wx in (-460, 460):
            for wy in (-330, 330):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"dolly_caster_{wx}_{wy}", 120, 60), *RUBBER),
                    x=wx,
                    y=wy,
                    z=60,
                    rx=90,
                )
                parts.append(wheel)

    # Twin vertical support posts (z=120..640)
    for px in (-420, 420):
        post = s3d.at(s3d.material(s3d.box(f"bumper_support_post_{px}", 80, 80, 520), *STEEL), x=px, y=0, z=120)
        parts.append(post)

    # Heavy line-array fly-bar bumper (1120 x 140 x 100 at z=640..740)
    fly_bar = s3d.at(s3d.material(s3d.box("line_array_fly_bar", 1120, 140, 100), *DARK), x=0, y=0, z=640)
    parts.append(fly_bar)

    # Shackle pins on top of fly-bar (z=740)
    with s3d.facets(8):
        for sx in (-320, 0, 320):
            pin = s3d.at(s3d.material(s3d.cylinder(f"shackle_pin_{sx}", 40, 40), *CHROME), x=sx, y=0, z=700)
            parts.append(pin)

    return s3d.assembly("ev_line_array_rigging_bumper_cart", *parts)
