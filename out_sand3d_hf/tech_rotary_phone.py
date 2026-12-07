"""Classic avocado-green desktop rotary telephone with scalloped wheel and sculpted handset."""
import sand3d as s3d

AVOCADO = ("glossy_plastic", "#6F8F46")
RUBBER = ("rubber", "#22252A")
CREAM = ("plastic", "#EDE8D8")
GLASS = ("glass", "#DCECF0")
CHROME = ("chrome", "#D8DDE3")


def build():
    parts = []
    # 4 rubber feet at z=0..12
    with s3d.facets(8):
        for name, fx, fy in [
            ("foot_fl", -68, -76),
            ("foot_fr", 68, -76),
            ("foot_bl", -68, 76),
            ("foot_br", 68, 76),
        ]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(name, 26, 12), *RUBBER), x=fx, y=fy, z=0))

    # Sloped trapezoidal bell body (180 x 210 x 80 mm at z=12..92)
    body_lower = s3d.at(s3d.material(s3d.box("phone_body_lower", 180, 210, 44), *AVOCADO), z=12)
    body_upper = s3d.at(s3d.material(s3d.box("phone_body_upper", 160, 120, 36), *AVOCADO), y=40, z=56)
    parts.extend([body_lower, body_upper])

    # Angled cream dial disc + clear glass scalloped finger wheel on front slope
    with s3d.facets(12):
        dial_disc = s3d.at(s3d.material(s3d.cylinder("cream_dial_disc", 104, 12), *CREAM), y=-48, z=54, rx=-20)
        finger_wheel = s3d.at(s3d.material(s3d.cylinder("glass_finger_wheel", 96, 10), *GLASS), y=-52, z=64, rx=-20)
        parts.extend([dial_disc, finger_wheel])

    # Chrome twin cradle forks
    fork_l = s3d.at(s3d.material(s3d.box("cradle_fork_l", 14, 24, 24), *CHROME), x=-46, y=42, z=90)
    fork_r = s3d.at(s3d.material(s3d.box("cradle_fork_r", 14, 24, 24), *CHROME), x=46, y=42, z=90)
    parts.extend([fork_l, fork_r])

    # Thick sculpted double-cupped handset (224 mm wide, reaching z=134)
    handset_bar = s3d.at(s3d.material(s3d.box("handset_grip_bar", 172, 36, 24), *AVOCADO), y=42, z=110)
    with s3d.facets(10):
        ear_cup = s3d.at(s3d.material(s3d.cylinder("handset_ear_cup", 64, 34), *AVOCADO), x=-80, y=42, z=96)
        mouth_cup = s3d.at(s3d.material(s3d.cylinder("handset_mouth_cup", 64, 34), *AVOCADO), x=80, y=42, z=96)
        parts.extend([handset_bar, ear_cup, mouth_cup])

    return s3d.assembly("tech_rotary_phone", *parts)
