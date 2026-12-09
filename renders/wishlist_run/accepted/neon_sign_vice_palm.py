"""Vice City palm silhouette neon sign."""
import sand3d as s3d

PLASTIC = ("plastic", "#20242A")
PINK = ("light", "#FF66C4")
MINT = ("light", "#38F0A8")
YELLOW = ("light", "#FFE45E")


def build():
    parts = []
    # Base plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("sign_plinth", 520, 70, 40), *PLASTIC), z=0))
    # Vertical backboard frame
    parts.append(s3d.at(s3d.material(s3d.box("backboard", 520, 16, 600), *PLASTIC), y=27, z=40))
    # Neon palm trunk (stepped segments)
    parts.append(s3d.at(s3d.material(s3d.box("trunk_seg_1", 48, 24, 180), *PINK), x=-40, y=-12, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("trunk_seg_2", 44, 24, 160), *PINK), x=-10, y=-12, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("trunk_seg_3", 40, 24, 140), *PINK), x=20, y=-12, z=340))
    # Neon palm fronds radiating from crown
    parts.append(s3d.at(s3d.material(s3d.box("frond_left", 180, 20, 36), *MINT), x=-110, y=-12, z=480, ry=-20))
    parts.append(s3d.at(s3d.material(s3d.box("frond_right", 180, 20, 36), *MINT), x=150, y=-12, z=480, ry=20))
    parts.append(s3d.at(s3d.material(s3d.box("frond_top", 36, 20, 120), *MINT), x=40, y=-12, z=480))
    # Setting sun bars behind the palm
    parts.append(s3d.at(s3d.material(s3d.box("sun_bar_1", 320, 16, 36), *YELLOW), x=20, y=10, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("sun_bar_2", 260, 16, 36), *YELLOW), x=20, y=10, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("sun_bar_3", 180, 16, 36), *YELLOW), x=20, y=10, z=360))
    return s3d.assembly("neon_sign_vice_palm", *parts)
