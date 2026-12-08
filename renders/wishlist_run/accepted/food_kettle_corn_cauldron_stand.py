"""Cast-iron outdoor kettle corn popping cauldron on burner ring with wooden paddle."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
FLAME = ("light", "#FF5A1A")
CORN = ("snow", "#FFF2B2")
OAK = ("oak", "#9C6B3B")

WIDTH = 920
DEPTH = 920
HEIGHT = 860


def build():
    parts = []
    with s3d.facets(8):
        # 3-legged cast-iron tripod ring (z=0..220)
        for i, (lx, ly) in enumerate([(-260, -260), (260, -260), (0, 300)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 44, 44, 220), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("burner_ring", 480, 36), *STEEL), z=200))
        # Glowing orange gas burner ring (z=220..260)
        parts.append(s3d.at(s3d.material(s3d.torus("gas_flame_ring", 380, 28), *FLAME), z=220))
        # Wide spherical cast-iron kettle cauldron (z=240..680)
        parts.append(s3d.at(s3d.material(s3d.sphere("kettle_belly", 560), *STEEL), z=240))
        parts.append(s3d.at(s3d.material(s3d.cone("kettle_neck", 420, 160, d2=320), *STEEL), z=680))
        # Popped corn mound overflowing the rim (z=800..860)
        parts.append(s3d.at(s3d.material(s3d.dome("popped_corn_mound", 340, 60), *CORN), z=800))
        # Oak stirring paddle resting across the cauldron rim (z=800..860)
        parts.append(s3d.at(s3d.material(s3d.box("paddle_handle", 32, 420, 24), *OAK), x=180, y=-40, z=800, ry=-12))
        parts.append(s3d.at(s3d.material(s3d.box("paddle_blade", 90, 120, 24), *OAK), x=180, y=180, z=800, ry=-12))

    return s3d.assembly("food_kettle_corn_cauldron_stand", *parts)
