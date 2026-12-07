"""Twin-post Starlight Drive-In theater roadside neon sign (2600x720x3600mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2E5482")
NEON1 = ("light", "#FFE266")
NEON2 = ("light", "#FF5288")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 2600, 720, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 180, 180, 3340), *STEEL), x=-1060, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 180, 180, 3340), *STEEL), x=1060, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("sign_panel", 2420, 280, 1480), *BODY), z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("neon_frame", 2300, 310, 1120), *NEON1), z=2060))
    parts.append(s3d.at(s3d.material(s3d.box("neon_crown", 2180, 240, 220), *NEON2), z=3360))
    return s3d.assembly("neon_sign_drivein_twin", *parts)
