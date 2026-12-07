"""Cylindrical bedside hand lotion dispenser bottle with curved pump nozzle (76x76x185 mm)."""
import sand3d as s3d

BOTTLE = ("ceramic", "#EAE4D8")
PUMP = ("plastic", "#23262C")
LABEL = ("fabric", "#D4C8B4")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("lotion_body", 74, 132), *BOTTLE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lotion_label", 75, 68), *LABEL), z=32))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_collar", 28, 22), *PUMP), z=132))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_stem", 12, 24), *PUMP), z=154))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("pump_spout", 48, 16, 12), *PUMP), 3), x=-16, z=172))
    return s3d.assembly("nightstand_hand_lotion_pump", *parts)
