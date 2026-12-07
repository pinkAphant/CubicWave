"""Cobble pedestrian crosswalk tile with marble zebra bars and stop bars."""
import sand3d as s3d

MORTAR = ("rock", "#696660")
MARBLE = ("marble", "#dedbd3")
WHITE = ("concrete", "#e6e4dc")
PIECE_META = {"colliderMode": "trimesh"}

BED = [(-3000, 0), (3000, 0), (3000, 93), (0, 97), (-3000, 93)]


def build():
    bed = s3d.at(s3d.extrude("crowned_cobble_roadbed", s3d.poly(BED), 6000),
                 rx=90, y=3000)
    parts = [s3d.material(bed, *MORTAR)]
    for i in range(6):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"zebra_bar_{i}", 450, 2200, 10),
                   x=-1375 + i * 550, z=90), *MARBLE))
    for i, cy in enumerate((-2400, 2400)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"stop_bar_{i}", 6000, 300, 10), y=cy, z=90), *WHITE))
    return s3d.assembly("c12_cobble_road_crosswalk_6x6", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_road_crosswalk_6x6.glb")
