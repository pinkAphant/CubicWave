"""Bavarian wooden beer-barrel tapper cart with brass-hooped oak keg."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
BRASS = ("brass", "#D6A84A")
IRON = ("steel", "#34383E")


def build():
    parts = []
    # Spoked oak cart chassis (1450 x 860 x 1350)
    for sx in (-620, 620):
        with s3d.facets(12):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{sx}", 520, 64), *OAK), x=sx, y=-320, z=260, rx=90)
            parts.append(wheel)
    plank = s3d.at(s3d.material(s3d.box("cart_bed", 1320, 760, 64), *OAK), z=320)
    parts.append(plank)

    # 700 mm brass-hooped oak keg cradled on bed
    with s3d.facets(12):
        keg = s3d.at(s3d.material(s3d.cylinder("oak_keg", 620, 720), *OAK), x=-120, z=384)
        parts.append(keg)
        for hz in (460, 920):
            hoop = s3d.at(s3d.material(s3d.cylinder(f"keg_hoop_{hz}", 660, 44), *BRASS), x=-120, z=hz)
            parts.append(hoop)

    # Front brass tap spigot
    tap = s3d.at(s3d.material(s3d.box("brass_tap", 44, 120, 44), *BRASS), x=-120, y=-360, z=520)
    parts.append(tap)

    # Rear tapper handle reaching z=1350
    for hy in (-240, 240):
        handle = s3d.at(s3d.material(s3d.box(f"handle_{hy}", 48, 48, 980), *OAK), x=620, y=hy, z=384)
        parts.append(handle)
    crossbar = s3d.at(s3d.material(s3d.box("handle_crossbar", 48, 560, 48), *OAK), x=620, z=1302)
    parts.append(crossbar)

    return s3d.assembly("wf_euro_beer_barrel_cart", *parts)
