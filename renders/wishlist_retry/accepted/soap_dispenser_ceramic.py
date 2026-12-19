"""Ribbed matte-white ceramic liquid soap dispenser with brass pump."""
import sand3d as s3d

CERAMIC = ("ceramic", "#EFECE6")
BRASS = ("brass", "#D6B04A")


def build():
    parts = []
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dispenser_body", 84, 122), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_collar", 48, 18), *BRASS), z=122))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_stem", 20, 24), *BRASS), z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_spout", 16, 48), *BRASS), x=-12, z=162, ry=90))
    return s3d.assembly("soap_dispenser_ceramic", *parts)
