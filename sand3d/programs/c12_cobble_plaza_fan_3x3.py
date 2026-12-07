"""Town-square fan-cobble tile with corner fan arcs and border strip."""
import math
import sand3d as s3d

SLAB = ("concrete", "#696864")
PALE = ("rock", "#9a968e")
CHARCOAL = ("rock", "#5e5c57")
PIECE_META = {"colliderMode": "trimesh"}


def sector(name, cx, cy, r0, r1, a0, a1, material):
    steps = 6
    angs = [math.radians(a0 + (a1 - a0) * i / steps) for i in range(steps + 1)]
    pts = [(cx + r0 * math.cos(a), cy + r0 * math.sin(a)) for a in angs]
    pts += [(cx + r1 * math.cos(a), cy + r1 * math.sin(a)) for a in reversed(angs)]
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts), 20), z=130)
    return s3d.material(ob, *material)


def build():
    parts = [s3d.material(
        s3d.at(s3d.box("plaza_slab", 3000, 3000, 130), z=0), *SLAB)]
    for sign, tag in ((-1, "south"), (1, "north")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"border_{tag}", 3000, 120, 20), y=sign * 1440, z=130),
            *PALE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"border_{tag}_side", 120, 2760, 20),
                   x=sign * 1440, z=130), *PALE))
    corners = [(-1380, -1380, 0), (1380, -1380, 90),
               (1380, 1380, 180), (-1380, 1380, 270)]
    for i, (cx, cy, a0) in enumerate(corners):
        parts.append(sector(f"fan_inner_{i}", cx, cy, 300, 700, a0, a0 + 90, PALE))
        parts.append(sector(f"fan_outer_{i}", cx, cy, 750, 1150, a0, a0 + 90,
                            CHARCOAL))
    return s3d.assembly("c12_cobble_plaza_fan_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_plaza_fan_3x3.glb")
