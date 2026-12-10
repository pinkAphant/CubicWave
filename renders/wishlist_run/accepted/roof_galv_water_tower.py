"""Rooftop industrial galvanized water tower seated at z=0."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2A8")
IRON = ("steel", "#363A40")
WOOD = ("pine", "#7A5432")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-520, 520):
            for sy in (-520, 520):
                parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 90, 90, 1200), *IRON), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_deck", 1420, 80), *IRON), z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_body", 1280, 880), *GALV), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cone("tank_cap", 1420, 240, d2=80), *IRON), z=2160))
    return s3d.assembly("roof_galv_water_tower", *parts)
