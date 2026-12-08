"""monster_trophy_mammoth_tusks — 1360x580x1420 mm mammoth tusk trophy arch.

Oak timber base clamping two sweeping curved ivory tusks bound with brass rings.
"""
import sand3d as s3d

OAK = ("oak", "#6E482C")
IVORY = ("plastic", "#E8E0CC")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # oak base: 1360 x 580 x 120
    parts.append(s3d.at(s3d.material(s3d.box("trophy_base", 1360, 580, 120), *OAK), z=0))
    # two clamp blocks gripping the tusk roots
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"clamp_{sx}", 120, 120, 160), *OAK), x=sx * 560, z=120))
    # sweeping curved ivory tusks: 10-gon sections along an arc
    with s3d.facets(10):
        for sx in (-1, 1):
            pts = []
            for i in range(6):
                t = i / 5.0
                x = sx * (560 + 120 * t)
                z = 200 + 1180 * t
                pts.append((x, 0, z))
            tusk = s3d.wire(f"tusk_{sx}", pts, 90)
            parts.append(s3d.material(tusk, *IVORY))
            # brass binding rings near the root
            for j, zz in enumerate((260, 340)):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"ring_{sx}_{j}", 110, 30), *BRASS), x=sx * 560, z=zz))
    return s3d.assembly("monster_trophy_mammoth_tusks", *parts)
