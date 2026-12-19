"""Miniature oak and brass wax-seal melting stove over a tealight candle (145x86x78 mm)."""
import sand3d as s3d

OAK = ("oak", "#6E4828")
BRASS = ("brass", "#D6B04A")
WAX = ("glossy_plastic", "#B81D24")
CANDLE = ("snow", "#F2EFE6")
FLAME = ("light", "#FFB830")


def build():
    parts = []
    # Oak base plate (145 x 86 x 14)
    parts.append(s3d.at(s3d.material(s3d.box("oak_base", 145, 86, 14), *OAK), z=0))

    # Tealight candle holder + candle + flame
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tealight_cup", 44, 16), *BRASS), x=-38, y=0, z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tealight_wax", 36, 22), *CANDLE), x=-38, y=0, z=30))
        parts.append(s3d.at(s3d.material(s3d.cone("tealight_flame", 12, 18, d2=2), *FLAME), x=-38, y=0, z=52))

    # Brass melting spoon resting on a small oak stand
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spoon_stand", 18, 24), *OAK), x=24, y=18, z=14))
        parts.append(s3d.at(s3d.material(s3d.sphere("spoon_bowl", 22), *BRASS), x=24, y=18, z=38))
        parts.append(s3d.at(s3d.material(s3d.box("spoon_handle", 8, 8, 56), *OAK), x=24, y=18, z=48, ry=25))

    # Wooden-handle brass wax stamp lying on the right
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stamp_handle", 24, 42), *OAK), x=48, y=-16, z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stamp_brass", 30, 18), *BRASS), x=48, y=-16, z=56))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wax_blob", 22, 10), *WAX), x=48, y=-16, z=74))

    return s3d.assembly("wax_seal_stamp_spoon", *parts)
