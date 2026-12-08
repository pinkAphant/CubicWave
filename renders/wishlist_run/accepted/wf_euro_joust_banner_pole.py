"""Medieval tournament jousting banner standard with swallowtail pennant."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
IRON = ("steel", "#34383E")
BLUE = ("fabric", "#28589A")
GOLD = ("brass", "#D4A843")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.cylinder("cross_base", 480, 48), z=0)
        cross_x = s3d.at(s3d.box("cross_base_x", 480, 64, 36), z=12)
        cross_y = s3d.at(s3d.box("cross_base_y", 64, 480, 36), z=12)
        pole = s3d.at(s3d.cylinder("oak_pole", 48, 2520), z=48)
        finial = s3d.at(s3d.cone("spear_finial", 56, 120, d2=8), z=2530)
        parts.extend([s3d.material(base, *IRON), s3d.material(cross_x, *IRON), s3d.material(cross_y, *IRON), s3d.material(pole, *OAK), s3d.material(finial, *GOLD)])

    # Heraldic swallowtail pennant (480 mm wide, 12 mm thick)
    banner = s3d.at(s3d.box("pennant_body", 420, 12, 680), x=210, z=1820)
    tail_l = s3d.at(s3d.box("swallowtail_l", 120, 12, 220), x=420, z=1680)
    tail_r = s3d.at(s3d.box("swallowtail_r", 120, 12, 220), x=420, z=2120)
    cross_v = s3d.at(s3d.box("heraldic_cross_v", 60, 16, 320), x=220, z=2020)
    cross_h = s3d.at(s3d.box("heraldic_cross_h", 220, 16, 60), x=220, z=2150)
    parts.extend([s3d.material(banner, *BLUE), s3d.material(tail_l, *BLUE), s3d.material(tail_r, *BLUE), s3d.material(cross_v, *GOLD), s3d.material(cross_h, *GOLD)])

    return s3d.assembly("wf_euro_joust_banner_pole", *parts)
