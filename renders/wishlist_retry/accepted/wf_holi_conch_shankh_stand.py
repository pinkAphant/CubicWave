"""Sacred white conch shell shankh on a three-legged brass cradle."""
import math
import sand3d as s3d

CERAMIC = ("ceramic", "#F4EFE6")
BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            ang = math.radians(i * 120)
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_leg_{i}", 22, 48), *BRASS),
                                x=48 * math.cos(ang), y=48 * math.sin(ang), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_cradle", 118, 22), *BRASS), z=42))

    with s3d.facets(12):
        # Main conch body (160 wide) + flared trumpet spout reaching x=+120
        body = s3d.at(s3d.material(s3d.sphere("conch_body", 160), *CERAMIC), x=-40, z=0)
        spout = s3d.at(s3d.material(s3d.cone("conch_spout", 110, 120, d2=26), *CERAMIC),
                       x=10, z=80, ry=90)
        parts.extend([body, spout])

    with s3d.facets(6):
        # Pointed spiral apex tip reaching z=180
        apex = s3d.at(s3d.material(s3d.cone("conch_apex", 70, 60, d2=12), *CERAMIC),
                      x=-40, z=120)
        parts.append(apex)

    return s3d.assembly("wf_holi_conch_shankh_stand", *parts)
