"""Grand Arcane Distillery Tower 920x720x1650 mm seated at z=0: rock furnace plinth, tall copper fractionating column with four glass sight-glasses, brass pressure gauge, and manifold (s3d.facets(12))."""
import sand3d as s3d

ROCK = ("rock", "#5A5C62")
COPPER = ("copper", "#C8723A")
GLASS = ("glass", "#D8F2F8")
BRASS = ("brass", "#D8A84E")
EMBER = ("light", "#FF7A2A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_plinth", 720, 320), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_ember", 300, 60), *EMBER), z=320))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column_base", 420, 120), *COPPER), z=380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fraction_column", 260, 900), *COPPER), z=500))
        parts.append(s3d.at(s3d.material(s3d.cone("column_cap", 300, 250, d2=60), *COPPER), z=1400))
        parts.append(s3d.at(s3d.material(s3d.sphere("gauge_dome", 140), *BRASS), x=220, z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("manifold_pipe", 90, 560), *COPPER), x=320, z=320))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sight_glass_{i}", 110, 120), *GLASS),
                                x=0, y=-130, z=620 + i * 200))
    return s3d.assembly("alchemy_arcane_distillery_tower", *parts)
