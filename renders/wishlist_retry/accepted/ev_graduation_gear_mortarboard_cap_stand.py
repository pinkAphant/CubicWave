"""Stylized low-poly graduation gear (mortarboard cap stand) seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
FABRIC = ("fabric", "#1C1E22")
BRASS = ("brass", "#E8C038")


def build():
    parts = []
    # Wooden display stand base at z=0
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("display_stand_base", 220, 32), *OAK), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("display_stand_stem", 48, 260), *OAK), z=32)
        parts.extend([base, stem])

    # Graduation mortarboard cap
    cap_crown = s3d.at(s3d.material(s3d.box("cap_crown", 180, 180, 76), *FABRIC), z=292)
    cap_board = s3d.at(s3d.material(s3d.box("cap_board", 380, 380, 20), *FABRIC), z=368)
    parts.extend([cap_crown, cap_board])

    # Brass button + hanging tassel
    with s3d.facets(6):
        button = s3d.at(s3d.material(s3d.cylinder("cap_button", 36, 16), *BRASS), z=388)
        cord = s3d.at(s3d.material(s3d.cylinder("tassel_cord", 12, 110), *BRASS), x=160, y=-160, z=280)
        tassel = s3d.at(s3d.material(s3d.cone("tassel_fringe", 36, 64, d2=14), *BRASS), x=160, y=-160, z=216)
        parts.extend([button, cord, tassel])

    return s3d.assembly("ev_graduation_gear_mortarboard_cap_stand", *parts)
