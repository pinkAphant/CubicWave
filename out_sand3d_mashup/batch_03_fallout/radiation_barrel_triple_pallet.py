"""Wooden shipping pallet carrying three leaking radiation barrels (1360x1280x1080mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#D2A224")
BAND = ("painted_metal", "#26282A")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#5CFF42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pallet_deck", 1340, 1240, 140), *WOOD), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_1", 560, 900), *DRUM), x=-320, y=-240, z=140))
        parts.append(s3d.at(s3d.material(s3d.torus("band_1", 568, 32), *BAND), x=-320, y=-240, z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_2", 560, 900), *DRUM), x=320, y=-240, z=140))
        parts.append(s3d.at(s3d.material(s3d.torus("band_2", 568, 32), *BAND), x=320, y=-240, z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_3", 560, 900), *DRUM), x=0, y=300, z=140))
        parts.append(s3d.at(s3d.material(s3d.torus("band_3", 568, 32), *BAND), x=0, y=300, z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sludge_ooze", 240, 18), *GLOW), x=0, y=0, z=140))
    return s3d.assembly("radiation_barrel_triple_pallet", *parts)
