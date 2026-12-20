"""Blast-Furnace Ore Smelter Pot 840x840x1320 mm seated at z=0: domed `rock` (#784638) brick cupola bound in `steel` (#32363e) hoops with pouring spout and `light` (#ff6818) molten glow (`s3d.facets(10)`)."""
import sand3d as s3d

ROCK = ("rock", "#784638")
STEEL = ("steel", "#32363E")
EMBER = ("light", "#FF6818")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cone("smelter_base", 840, 180, 620), *ROCK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("smelter_belly", 620, 760), *ROCK), z=180))
        parts.append(s3d.at(s3d.material(s3d.dome("smelter_dome", 620, 380), *ROCK), z=940))
        parts.append(s3d.at(s3d.material(s3d.cylinder("smelter_chimney", 220, 220), *ROCK), z=1100))
        parts.append(s3d.at(s3d.material(s3d.torus("hoop_low", 640, 36), *STEEL), z=320))
        parts.append(s3d.at(s3d.material(s3d.torus("hoop_high", 640, 36), *STEEL), z=760))
        parts.append(s3d.at(s3d.material(s3d.box("smelter_spout", 120, 260, 90), *STEEL), y=-340, z=520))
        parts.append(s3d.at(s3d.material(s3d.box("smelter_ember", 220, 120, 140), *EMBER), y=-300, z=220))
    return s3d.assembly("smithy_copper_smelter_pot", *parts)
