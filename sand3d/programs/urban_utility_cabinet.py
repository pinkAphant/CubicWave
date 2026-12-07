"""Metric sidewalk utility cabinet with separate door, vents, and service mount."""
import sand3d as s3d
from urban_prop_kit import STEEL, DARK, YELLOW, CONCRETE, prop_meta, at_box, group, assembly

PIECE_META = prop_meta("urban_utility_cabinet", "sidewalk.utility_service", [1000, 600], [1100, 800, 1600], serviceClearanceFrontMm=900)
PIECE_META["no_collider"] = [f"utility_vent_{i}" for i in range(4)] + ["utility_warning"]


def build():
    slab = s3d.material(at_box("utility_slab", 1000, 600, 100), *CONCRETE)
    body = s3d.material(at_box("utility_body", 900, 500, 1350, z=100), *STEEL)
    door = s3d.material(at_box("utility_door", 780, 35, 1150, y=-267, z=190), *DARK)
    vents = [at_box(f"utility_vent_{i}", 500, 15, 25, y=-290, z=1050 + i * 55) for i in range(4)]
    vent_group = s3d.material(s3d.group("utility_vents", *vents), *STEEL)
    warning = s3d.material(at_box("utility_warning", 180, 12, 180, y=-292, z=550), *YELLOW)
    return assembly("urban_utility_cabinet", slab, body, door, vent_group, warning)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_utility_cabinet.glb")
