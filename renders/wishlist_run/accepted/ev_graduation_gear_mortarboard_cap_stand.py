"""Stylized low-poly graduation gear (mortarboard cap stand) with brass tassel."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
FABRIC = ("fabric", "#1C1E22")
BRASS = ("brass", "#E8C038")


def build():
    parts = []
    with s3d.facets(12):
        # Wooden display stand seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 220, 36), *OAK), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("stand_stem", 48, 220), *OAK), z=36)
        parts.extend([base, stem])

        # Mortarboard cap crown + brim
        crown = s3d.at(s3d.material(s3d.cylinder("cap_crown", 180, 110), *FABRIC), z=256)
        brim = s3d.at(s3d.material(s3d.box("cap_brim", 380, 380, 24), *FABRIC), z=366)
        parts.extend([crown, brim])

        # Brass button on top of crown
        button = s3d.at(s3d.material(s3d.cylinder("cap_button", 36, 16), *BRASS), z=476)
        parts.append(button)

        # Hanging brass tassel cord + tassel head
        cord = s3d.at(s3d.material(s3d.cylinder("tassel_cord", 12, 120), *BRASS), x=170, y=0, z=366)
        tassel = s3d.at(s3d.material(s3d.cylinder("tassel_head", 34, 64), *BRASS), x=170, y=0, z=310)
        parts.extend([cord, tassel])

    return s3d.assembly("ev_graduation_gear_mortarboard_cap_stand", *parts)
