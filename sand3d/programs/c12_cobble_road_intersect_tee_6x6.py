"""Three-way T-junction cobble intersection with arched fan branch setts."""
import math
import sand3d as s3d

MORTAR = ("concrete", "#585754")
GUTTER = ("rock", "#89857d")
COBBLE = ("rock", "#706d67")
COBBLE_ALT = ("rock", "#615e59")
PIECE_META = {"colliderMode": "trimesh"}


def fan(name, r0, r1, material):
    steps = 8
    angs = [math.radians(140 + 80 * i / steps) for i in range(steps + 1)]
    pts = [(3000 + r0 * math.cos(a), r0 * math.sin(a)) for a in angs]
    pts += [(3000 + r1 * math.cos(a), r1 * math.sin(a)) for a in reversed(angs)]
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts), 8), z=92)
    return s3d.material(ob, *material)


def build():
    parts = [s3d.material(
        s3d.at(s3d.box("junction_slab", 6000, 6000, 92), z=0), *MORTAR),
        s3d.material(
            s3d.at(s3d.box("gutter_shoulder", 600, 6000, 8), x=-2700, z=92),
            *GUTTER)]
    for i in range(12):
        x0 = -2400 + i * 450
        mat = COBBLE if i % 2 else COBBLE_ALT
        if x0 + 450 <= 600:
            parts.append(s3d.material(
                s3d.at(s3d.box(f"field_course_{i}", 450, 6000, 8),
                       x=x0 + 225, z=92), *mat))
        else:
            for j, cy in enumerate((-2250, 2250)):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"field_course_{i}_{j}", 450, 1500, 8),
                           x=x0 + 225, y=cy, z=92), *mat))
    for k, (r0, r1) in enumerate(((500, 900), (950, 1350),
                                  (1400, 1800), (1850, 2250))):
        parts.append(fan(f"branch_fan_{k}", r0, r1,
                         COBBLE if k % 2 else COBBLE_ALT))
    return s3d.assembly("c12_cobble_road_intersect_tee_6x6", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_road_intersect_tee_6x6.glb")
