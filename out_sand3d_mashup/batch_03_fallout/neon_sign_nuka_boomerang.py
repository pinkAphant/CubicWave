"""Atomic boomerang-frame Nuka-Cola roadside neon sign (2200x620x3400mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#B82424")
NEON1 = ("light", "#FFE45E")
NEON2 = ("light", "#FF4268")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 760, 620, 260), *CONCRETE), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_pole", 200, 2780), *STEEL), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign", 2200, 260, 1080), *BODY), z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_1", 2020, 290, 320), *NEON1), z=2480))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_2", 1880, 290, 260), *NEON2), z=2080))
    parts.append(s3d.at(s3d.material(s3d.wedge("top_fin", 360, 240, 420, top=40), *NEON2), z=2980))
    return s3d.assembly("neon_sign_nuka_boomerang", *parts)
