"""Merchant Guild Coin Standard 640x440x2200 mm seated at z=0: oak turned post, brass balance-scale finial, emerald velvet banner."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
BRASS = ("brass", "#E8BE48")
VELVET = ("velvet", "#246848")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("banner_base", 440, 90), *OAK), z=0)
        post = s3d.at(s3d.material(s3d.cylinder("turned_post", 72, 2020), *OAK), z=90)
        crossbar = s3d.at(s3d.material(s3d.cylinder("crossbar", 44, 640), *OAK), x=-320, z=2020, ry=90)
        finial = s3d.at(s3d.material(s3d.sphere("scale_finial", 110), *BRASS), z=2090)
        beam = s3d.at(s3d.material(s3d.box("scale_beam", 420, 24, 24), *BRASS), z=2140)
        pan_l = s3d.at(s3d.material(s3d.cylinder("scale_pan_l", 90, 20), *BRASS), x=-190, z=2060)
        pan_r = s3d.at(s3d.material(s3d.cylinder("scale_pan_r", 90, 20), *BRASS), x=190, z=2060)
        cord_l = s3d.at(s3d.material(s3d.box("scale_cord_l", 12, 12, 60), *BRASS), x=-190, z=2080)
        cord_r = s3d.at(s3d.material(s3d.box("scale_cord_r", 12, 12, 60), *BRASS), x=190, z=2080)
    cloth = s3d.at(s3d.material(s3d.box("emerald_banner", 520, 20, 1180), *VELVET), y=-10, z=840)
    return s3d.assembly("guild_banner_merchant_guild", base, post, crossbar, finial, beam,
                        pan_l, pan_r, cord_l, cord_r, cloth)
