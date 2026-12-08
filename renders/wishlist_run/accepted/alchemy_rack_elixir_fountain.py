"""Tiered Elixir Tasting Fountain 580x580x940 mm: brass fountain tower with six rimmed glass cups."""
import sand3d as s3d

BRASS = ("brass", "#D8A84E")
POTION = ("light", "#FF58B8")
GLASS = ("glass", "#F4D8E8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_base", 580, 60), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("basin_bowl", 420, 120), *BRASS), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("basin_elixir", 380, 90), *POTION), z=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column", 90, 560), *BRASS), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mid_bowl", 280, 90), *BRASS), z=480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mid_elixir", 240, 70), *POTION), z=500))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_bowl", 180, 80), *BRASS), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_elixir", 150, 60), *POTION), z=760))
        parts.append(s3d.at(s3d.material(s3d.sphere("elixir_orb", 120), *POTION), z=820))
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cup_{i}", 90, 110), *GLASS), x=245, y=0, z=180, rz=i * 60))
    return s3d.assembly("alchemy_rack_elixir_fountain", *parts)
