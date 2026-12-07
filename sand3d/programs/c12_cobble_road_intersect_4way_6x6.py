"""Four-way cobble box intersection with z-stepped diagonal diamond medallion."""
import math
import sand3d as s3d

MORTAR = ("concrete", "#585754")
PALE = ("rock", "#8c8880")
DARK = ("rock", "#66635e")
GUTTER = ("rock", "#89857d")
PIECE_META = {"colliderMode": "trimesh"}


def diamond(r):
    return [(r, 0), (0, r), (-r, 0), (0, -r)]


def sector(name, cx, cy, r, a0, material):
    steps = 6
    angs = [math.radians(a0 + 90 * i / steps) for i in range(steps + 1)]
    pts = [(cx, cy)] + [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in angs]
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts), 8), z=86)
    return s3d.material(ob, *material)


def build():
    approach, outer, inner = diamond(2650), diamond(2200), diamond(1800)
    parts = [s3d.material(
        s3d.at(s3d.box("intersection_slab", 6000, 6000, 86), z=0), *MORTAR)]
    parts.append(s3d.material(
        s3d.at(s3d.extrude("center_crown_apron", s3d.poly(approach), 6), z=86), *MORTAR))
    for side in range(4):
        pts = [outer[side], outer[(side + 1) % 4],
               inner[(side + 1) % 4], inner[side]]
        parts.append(s3d.material(
            s3d.at(s3d.extrude(f"medallion_border_{side}", s3d.poly(pts), 8), z=92),
            *PALE))
    parts.append(s3d.material(
        s3d.at(s3d.extrude("medallion_center", s3d.poly(inner), 8), z=92), *DARK))
    for i, (cx, cy, a0) in enumerate(((-3000, -3000, 0), (3000, -3000, 90),
                                      (3000, 3000, 180), (-3000, 3000, 270))):
        parts.append(sector(f"corner_gutter_{i}", cx, cy, 1400, a0, GUTTER))
    return s3d.assembly("c12_cobble_road_intersect_4way_6x6", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_road_intersect_4way_6x6.glb")
