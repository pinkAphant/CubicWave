"""Glass-Door Curio Specimen Cabinet 960x420x1860 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#5E3E28")
GLASS = ("glass", "#D8F2F8")
BRASS = ("brass", "#C99F44")
BONE = ("ceramic", "#EAE4D8")
CRYSTAL = ("light", "#78E8FF")
HERB = ("leaf", "#4A7A3E")


def build():
    parts = []
    # Base plinth & lower solid cabinet (z=0..860)
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 960, 420, 80), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_cab", 920, 380, 780), *OAK), z=80))

    # Upper vitrine frame (z=860..1860)
    parts.append(s3d.at(s3d.material(s3d.box("vitrine_deck", 960, 420, 40), *OAK), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("vitrine_top", 960, 420, 40), *OAK), z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 920, 24, 920), *OAK), y=190, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("side_l", 24, 380, 920), *OAK), x=-468, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("side_r", 24, 380, 920), *OAK), x=468, z=900))

    # Twin glass doors with oak frames & brass knobs
    for side, dx in [("left", -225), ("right", 225)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"door_glass_{side}", 410, 12, 880), *GLASS), x=dx, y=-194, z=920))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_rail_t_{side}", 430, 20, 36), *OAK), x=dx, y=-194, z=1760))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_rail_b_{side}", 430, 20, 36), *OAK), x=dx, y=-194, z=900))
        parts.append(s3d.at(s3d.material(s3d.box(f"knob_{side}", 20, 20, 40), *BRASS), x=dx + (180 if side == "left" else -180), y=-206, z=1320))

    # Interior shelves + curios (skulls, crystals, herb bottles)
    parts.append(s3d.at(s3d.material(s3d.box("shelf_mid", 912, 340, 20), *OAK), y=10, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_top", 912, 340, 20), *OAK), y=10, z=1540))

    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_1", 110), *BONE), x=-260, y=20, z=900))
        parts.append(s3d.at(s3d.material(s3d.cone("crystal_2", 90, 180), *CRYSTAL), x=240, y=20, z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_3", 64, 160), *HERB), x=-280, y=20, z=1240))
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_4", 100), *BONE), x=260, y=20, z=1240))
        parts.append(s3d.at(s3d.material(s3d.cone("crystal_5", 80, 160), *CRYSTAL), x=-220, y=20, z=1560))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_6", 60, 140), *HERB), x=240, y=20, z=1560))

    return s3d.assembly("apothecary_curio_cabinet", *parts)
