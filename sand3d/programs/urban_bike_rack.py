"""Metric three-dock inverted-U bike rack with open, trimesh collision."""
import sand3d as s3d
from urban_prop_kit import STEEL, prop_meta, at_box, group, assembly

PIECE_META = prop_meta("urban_bike_rack", "sidewalk.bike_parking", [1800, 700], [2400, 1400, 1200], docks=3)
PIECE_META["colliderMode"] = "trimesh"


def build():
    racks = []
    for i, x in enumerate((-600, 0, 600)):
        racks.extend([
            at_box(f"bike_rack_post_l_{i}", 70, 70, 800, x=x, y=-300),
            at_box(f"bike_rack_post_r_{i}", 70, 70, 800, x=x, y=300),
            at_box(f"bike_rack_top_{i}", 70, 670, 70, x=x, z=730),
            at_box(f"bike_rack_foot_l_{i}", 180, 180, 20, x=x, y=-300),
            at_box(f"bike_rack_foot_r_{i}", 180, 180, 20, x=x, y=300),
        ])
    return assembly("urban_bike_rack", group("bike_rack_tubes", racks, STEEL))


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_bike_rack.glb")
