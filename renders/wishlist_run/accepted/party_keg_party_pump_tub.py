"""Iced quarter-barrel beer keg with brass picnic tap in a blue party tub."""
import sand3d as s3d

BLUE = ("plastic", "#2563EB")
ICE = ("snow", "#EAF6FA")
STEEL = ("brushed_steel", "#C2C8CE")
BRASS = ("brass", "#D4A843")


def build():
    parts = []
    with s3d.facets(8):
        tub = s3d.at(s3d.material(s3d.cylinder("party_tub", 480, 220), *BLUE), z=0)
        tub = s3d.cut(tub, s3d.at(s3d.cylinder("tub_cavity", 420, 200), z=30))
        parts.append(tub)
        parts.append(s3d.at(s3d.material(s3d.cylinder("ice_bed", 410, 120), *ICE), z=30))
        parts.append(s3d.at(s3d.material(s3d.cylinder("keg_body", 320, 420), *STEEL), z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("keg_top", 340, 30), *STEEL), z=570))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_stem", 44, 140), *BRASS), z=600))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_handle", 34, 180), *BRASS), x=-90, z=706, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_spout", 24, 110), *BRASS), x=150, z=300, ry=90))
        parts.append(s3d.at(s3d.material(s3d.torus("tap_hose_coil", 120, 20), *BRASS), x=200, z=120, rx=90))
    return s3d.assembly("party_keg_party_pump_tub", *parts)
