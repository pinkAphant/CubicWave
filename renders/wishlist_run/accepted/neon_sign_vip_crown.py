"""Club VIP plastic neon crown sign seated at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#202226")
GOLD = ("light", "#ffd24c")
PINK = ("light", "#ff44cc")


def build():
    parts = []
    # Stepped dark plastic base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("sign_base", 540, 65, 48), *PLASTIC), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("sign_backing", 500, 24, 372), *PLASTIC), y=12, z=48))

    # Five-point neon crown tubes
    parts.append(s3d.at(s3d.material(s3d.box("crown_base", 420, 16, 24), *GOLD), y=-12, z=240))
    for cx, ch in ((-160, 110), (-80, 160), (0, 200), (80, 160), (160, 110)):
        parts.append(s3d.at(s3d.material(s3d.box(f"crown_spike_{cx}", 24, 16, ch), *GOLD), x=cx, y=-12, z=264))

    # Pink VIP neon bar
    parts.append(s3d.at(s3d.material(s3d.box("vip_bar", 320, 16, 48), *PINK), y=-12, z=100))

    return s3d.assembly("neon_sign_vip_crown", *parts)
