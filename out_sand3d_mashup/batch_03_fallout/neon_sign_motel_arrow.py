"""Arrow-shaped Mojave desert highway motel neon marquee (2400x620x3200mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#247C82")
NEON1 = ("light", "#FF689A")
NEON2 = ("light", "#FFE45C")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 760, 620, 260), *CONCRETE), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_pole", 200, 2580), *STEEL), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign", 2400, 260, 1080), *BODY), z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_1", 2220, 290, 320), *NEON1), z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_2", 2080, 290, 260), *NEON2), z=1880))
    parts.append(s3d.at(s3d.material(s3d.wedge("top_fin", 360, 240, 420, top=40), *NEON2), z=2780))
    return s3d.assembly("neon_sign_motel_arrow", *parts)
