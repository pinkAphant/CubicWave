"""Starburst Red Rocket gas-station roadside pole sign (1800x640x3800mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#C82824")
NEON1 = ("light", "#FFE87A")
NEON2 = ("light", "#42E8FF")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 760, 640, 260), *CONCRETE), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_pole", 200, 3180), *STEEL), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign", 1800, 260, 1080), *BODY), z=2340))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_1", 1620, 290, 320), *NEON1), z=2880))
    parts.append(s3d.at(s3d.material(s3d.box("neon_face_2", 1480, 290, 260), *NEON2), z=2480))
    parts.append(s3d.at(s3d.material(s3d.wedge("top_fin", 360, 240, 420, top=40), *NEON2), z=3380))
    return s3d.assembly("neon_sign_red_rocket_pole", *parts)
