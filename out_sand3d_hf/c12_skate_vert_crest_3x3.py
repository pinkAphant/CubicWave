"""Quarter pipe flowing into a faceted arched concrete vert crest."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 3000, 2700
CONCRETE = ("concrete", "#d6d2c6")
RED = ("painted_metal", "#cc3a2b")


def _profile(name, yz, thickness):
    return s3d.extrude(name, s3d.poly([(-z, y) for y, z in yz]), thickness)


def build():
    curve = []
    for i in range(17):
        a = math.radians(90 * i / 16)
        curve.append((-1500 + round(1500 * math.sin(a)), 1500 - round(1500 * math.cos(a))))
    transition_yz = [(-1500, 0), (1500, 0), (1500, 1440), (0, 1440), (0, 1500)]
    transition_yz += list(reversed(curve[:-1]))
    parts = [s3d.material(s3d.at(
        _profile("sixteen_segment_crest_transition", transition_yz, 2992), ry=90, x=-1496), *CONCRETE)]

    crest_points = []
    for i in range(17):
        x = -1500 + i * 3000 // 16
        z = 1500 + round(1170 * math.sqrt(max(0.0, 1.0 - (x / 1500) ** 2)))
        crest_points.append((x, z))
    for i in range(16):
        x0, z0 = crest_points[i]
        x1, z1 = crest_points[i + 1]
        xc = (x0 + x1) // 2
        top = max(z0, z1)
        parts.append(s3d.material(s3d.at(
            s3d.box(f"faceted_arch_crest_wall_{i + 1:02d}", x1 - x0, 200, top - 1440),
            x=xc, y=100, z=1440), *CONCRETE))
    coping_points = [(max(-1470, min(1470, x)), z) for x, z in crest_points]
    with s3d.facets(10):
        for i in range(16):
            x0, z0 = coping_points[i]
            x1, z1 = coping_points[i + 1]
            parts.append(s3d.material(s3d.wire(
                f"curved_red_crest_coping_{i + 1:02d}",
                [(x0, -4 if i % 2 == 0 else 4, z0),
                 (x1, -4 if i % 2 == 0 else 4, z1)], 60), *RED))
    return s3d.assembly("c12_skate_vert_crest_3x3", *parts)
