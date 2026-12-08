"""La Catrina skeletal bust with acoustic guitar seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F0E8DA")
HAT = ("fabric", "#6E2585")
GUITAR = ("oak", "#8A5228")
DARK = ("ceramic", "#222428")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 320, 16), *HAT), z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_crown", 170, 110), *HAT), z=356))
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_head", 150), *CERAMIC), z=190))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 64, 60), *CERAMIC), z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("torso", 180, 150), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 34), *DARK), x=-32, y=62, z=260))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 34), *DARK), x=32, y=62, z=260))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_body", 220, 48, 280), *GUITAR), y=120, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_neck", 48, 24, 220), *GUITAR), y=120, z=280))
    return s3d.assembly("wf_ddlm_catrina_guitar_bust", *parts)
