"""Drive-thru pneumatic cash-carrier teller console with glass dispatch tube."""
import sand3d as s3d

STEEL = ("brushed_steel", "#969CA2")
GLASS = ("glass", "#CDE4EA")
BLUE = ("plastic", "#2E5A88")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Brushed steel sloped desk pod (360 x 440 x 220 at z=0)
    pod = s3d.at(s3d.material(s3d.box("teller_desk_pod", 360, 440, 220), *STEEL), z=0)
    parts.append(pod)

    # Clear glass dispatch cylinder tube on right side (d=120, h=300 at z=220..520)
    with s3d.facets(14):
        tube = s3d.at(s3d.material(s3d.cylinder("dispatch_glass_tube", 120, 300), *GLASS), x=100, y=80, z=220)
        parts.append(tube)

    # Blue send button + brass latch on front face
    btn = s3d.at(s3d.material(s3d.box("send_button", 48, 24, 48), *BLUE), x=-80, y=-224, z=120)
    latch = s3d.at(s3d.material(s3d.box("brass_latch", 36, 20, 56), *BRASS), x=80, y=-224, z=110)
    parts.extend([btn, latch])

    return s3d.assembly("retro_pneumatic_cash_desk", *parts)
