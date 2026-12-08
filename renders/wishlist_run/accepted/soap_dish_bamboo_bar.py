"""Slotted oak bamboo soap dish with a rounded ceramic oatmeal bar."""
import sand3d as s3d

OAK = ("oak", "#C29B64")
CERAMIC = ("ceramic", "#E6DEC8")


def build():
    parts = []
    for name, x in (("left_side_rail", -52), ("right_side_rail", 52)):
        parts.append(s3d.at(s3d.material(s3d.box(name, 20, 86, 12), *OAK), x=x, z=0))
    for name, y in (("front_cross_rail", -33), ("back_cross_rail", 33)):
        parts.append(s3d.at(s3d.material(s3d.box(name, 84, 20, 12), *OAK), y=y, z=0))
    for i, x in enumerate((-30, -10, 10, 30)):
        parts.append(s3d.at(s3d.material(s3d.box(f"drain_slat_{i}", 10, 46, 10), *OAK), x=x, z=2))
    with s3d.facets(8):
        soap = s3d.extrude("oatmeal_soap_bar", s3d.ellipse(96, 58), 24)
        soap = s3d.chamfer(soap, 8)
        parts.append(s3d.at(s3d.material(soap, *CERAMIC), z=12))
    return s3d.assembly("soap_dish_bamboo_bar", *parts)
