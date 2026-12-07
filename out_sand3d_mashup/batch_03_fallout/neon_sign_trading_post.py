"""Salvaged corrugated-frame trading-post glowing arrow sign (2000x600x2900mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6E4C36")
NEON1 = ("light", "#5CFF78")
NEON2 = ("light", "#FFB838")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 760, 600, 260), *CONCRETE), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_pole", 200, 2280), *STEEL), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign", 2000, 260, 1080), *BODY), z=1440))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_1", 1820, 290, 320), *NEON1), z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_2", 1680, 290, 260), *NEON2), z=1580))
    parts.append(s3d.at(s3d.material(s3d.wedge("top_fin", 360, 240, 420, top=40), *NEON2), z=2480))
    return s3d.assembly("neon_sign_trading_post", *parts)
