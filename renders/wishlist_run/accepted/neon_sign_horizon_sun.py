"""Outrun `plastic` (#1e2026) sliced-sun neon sign seated at z=0 with `light` (#ff6828) gradient sun bars and `light` (#a844ff) horizon grid."""
import sand3d as s3d

PLASTIC = ("plastic", "#1e2026")
ORANGE = ("light", "#ff6828")
PURPLE = ("light", "#a844ff")

WIDTH = 640
DEPTH = 60
HEIGHT = 460


def build():
    parts = []
    # Base plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("sign_plinth", WIDTH, DEPTH, 40), *PLASTIC), z=0))
    # Backing board
    parts.append(s3d.at(s3d.material(s3d.box("sign_backing", WIDTH - 40, 24, HEIGHT - 40), *PLASTIC), z=40))

    # Purple horizon grid bars at the bottom
    for i in range(4):
        gz = 60 + i * 34
        gw = 520 - i * 60
        parts.append(s3d.at(s3d.material(s3d.box(f"horizon_bar_{i}", gw, 16, 14), *PURPLE), y=-18, z=gz))

    # Orange sliced-sun bars above the horizon
    for i in range(6):
        gz = 210 + i * 40
        gw = 340 - i * 36
        parts.append(s3d.at(s3d.material(s3d.box(f"sun_bar_{i}", gw, 16, 22), *ORANGE), y=-18, z=gz))

    return s3d.assembly("neon_sign_horizon_sun", *parts)
