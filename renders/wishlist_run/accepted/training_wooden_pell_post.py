"""Knight's Wooden Pell Sparring Post 460x460x1680 mm seated at z=0: oak octagonal timber post wrapped in fabric rope padding with sword-scarred bark strike zones (s3d.facets(8))."""
import sand3d as s3d

OAK = ("oak", "#6E4C30")
ROPE = ("fabric", "#B89C70")
BARK = ("bark", "#5A4028")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("base_plinth", 460, 120), *OAK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("timber_post", 220, 1560), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rope_wrap_low", 260, 260), *ROPE), z=920))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rope_wrap_high", 260, 260), *ROPE), z=1240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("scar_band", 244, 120), *BARK), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cone("post_cap", 220, 80, d2=40), *OAK), z=1600))
    return s3d.assembly("training_wooden_pell_post", *parts)
