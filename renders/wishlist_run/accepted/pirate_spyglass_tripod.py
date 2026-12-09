"""Brass Spyglass Tripod Stand 680x680x1460 mm seated at z=0: three-legged walnut surveyor tripod with brass gimbal cradling a telescoping brass nautical spyglass (s3d.facets(12))."""
import sand3d as s3d

WALNUT = ("walnut", "#583822")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#BFE4F0")


def build():
    parts = []
    # Three splayed walnut tripod legs (680 mm footprint)
    for i, (lx, ly) in enumerate(((0, -320), (-277, 160), (277, 160))):
        leg = s3d.material(s3d.box("tripod_leg_%d" % i, 44, 44, 1000), *WALNUT)
        parts.append(s3d.at(leg, x=lx, y=ly, z=0, rx=-ly / 1000 * 57.29578, ry=lx / 1000 * 57.29578))
    hub = s3d.material(s3d.box("tripod_hub", 120, 120, 90), *WALNUT)
    parts.append(s3d.at(hub, z=940))
    # Brass gimbal cradle
    parts.append(s3d.at(s3d.material(s3d.box("gimbal_post", 40, 40, 120), *BRASS), z=1030))
    parts.append(s3d.at(s3d.material(s3d.box("gimbal_yoke", 220, 30, 30), *BRASS), z=1140))
    # Telescoping brass spyglass (12-facet)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spyglass_eyepiece", 60, 180), *BRASS), z=1200, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spyglass_mid", 84, 260), *BRASS), x=180, z=1200, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spyglass_objective", 110, 220), *BRASS), x=440, z=1200, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spyglass_lens", 96, 16), *GLASS), x=656, z=1200, ry=90))
    return s3d.assembly("pirate_spyglass_tripod", *parts)
