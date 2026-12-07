"""Steel-post hanging-bracket wasteland saloon neon sign (1640x520x3100mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6E4228")
NEON1 = ("light", "#FFAA38")
NEON2 = ("light", "#FF5238")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 620, 520, 240), *CONCRETE), x=-510, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post", 180, 180, 2860), *STEEL), x=-510, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("arm", 1320, 120, 120), *STEEL), x=140, z=2880))
    parts.append(s3d.at(s3d.material(s3d.box("sign_board", 1100, 200, 960), *BODY), x=200, z=1760))
    parts.append(s3d.at(s3d.material(s3d.box("neon_tube", 980, 230, 520), *NEON1), x=200, z=1980))
    return s3d.assembly("neon_sign_saloon_hanging", *parts)
