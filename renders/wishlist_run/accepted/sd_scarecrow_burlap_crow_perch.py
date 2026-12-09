"""Burlap-sack scarecrow seated at z=0 with a perched crow."""
import sand3d as s3d

OAK = ("oak", "#5A3B24")
BURLAP = ("fabric", "#B89B72")
HAT = ("fabric", "#382C26")
DENIM = ("fabric", "#334B6E")
CROW = ("plastic", "#1C1E22")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_base", 120, 1200), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("cross_arm", 1050, 48, 48), *OAK), z=1080))
        parts.append(s3d.at(s3d.material(s3d.sphere("burlap_head", 240), *BURLAP), z=1220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 420, 24), *HAT), z=1430))
        parts.append(s3d.at(s3d.material(s3d.cone("hat_cone", 220, 320, d2=24), *HAT), z=1454))
        parts.append(s3d.at(s3d.material(s3d.box("overalls_torso", 320, 180, 420), *DENIM), z=720))
        parts.append(s3d.at(s3d.material(s3d.box("sleeve_l", 220, 120, 120), *DENIM), x=-320, z=1044))
        parts.append(s3d.at(s3d.material(s3d.box("sleeve_r", 220, 120, 120), *DENIM), x=320, z=1044))
        parts.append(s3d.at(s3d.material(s3d.sphere("crow_body", 120), *CROW), x=-420, z=1164))
        parts.append(s3d.at(s3d.material(s3d.sphere("crow_head", 72), *CROW), x=-420, z=1260))
    return s3d.assembly("sd_scarecrow_burlap_crow_perch", *parts)
