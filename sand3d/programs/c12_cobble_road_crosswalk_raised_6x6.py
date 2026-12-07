"""Raised traffic-calming cobble speed-table crosswalk."""
import sand3d as s3d

BODY = ("concrete", "#7a7974")
TILE_A = ("concrete", "#8f8e88")
TILE_B = ("concrete", "#6e6d68")
TERRA = ("ceramic", "#9b4d3c")
PALE = ("rock", "#d2cec4")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = [s3d.material(
        s3d.at(s3d.box("road_base", 6000, 6000, 100), z=0), *BODY),
        s3d.material(
            s3d.at(s3d.box("crossing_table", 6000, 2600, 40), z=100), *TERRA)]
    for i in range(5):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"zebra_strip_{i}", 450, 2600, 20),
                   x=-1100 + i * 550, z=130), *PALE))
    for side in (-1, 1):
        for step, (yc, hb) in enumerate(((1525, 30), (1975, 10))):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"apron_step_{side}_{step}", 6000, 450, hb),
                       y=side * yc, z=100), *BODY))
            for t in range(10):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"checker_{side}_{step}_{t}", 600, 450, 10),
                           x=-2700 + t * 600, y=side * yc, z=100 + hb),
                    *(TILE_A if (t + step) % 2 else TILE_B)))
    return s3d.assembly("c12_cobble_road_crosswalk_raised_6x6", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_road_crosswalk_raised_6x6.glb")
