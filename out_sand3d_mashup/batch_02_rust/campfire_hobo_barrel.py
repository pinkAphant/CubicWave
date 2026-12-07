"""Perforated hobo burn barrel with glowing coals and top grill ring 680x680x960 mm."""
import sand3d as s3d

DRUM = ("painted_metal", "#7C3E28")
STEEL = ("steel", "#3E4348")
EMBER = ("light", "#FF6218")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.tube("barrel_wall", 660, 600, 920), *DRUM), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_1", 674, 24), *STEEL), z=320))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_2", 674, 24), *STEEL), z=640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coal_bed", 580, 280), *EMBER), z=620))
        parts.append(s3d.at(s3d.material(s3d.torus("top_ring", 660, 28), *STEEL), z=920))
    return s3d.assembly("campfire_hobo_barrel", *parts)
