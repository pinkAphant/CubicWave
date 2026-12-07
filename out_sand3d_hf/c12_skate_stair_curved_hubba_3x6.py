"""Wide eight-step plaza stair with an outward-sweeping segmented hubba."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 6000, 1920
STAIR_W, GOING, COUNT = 2200, 600, 8
CONCRETE = ("concrete", "#d4d0c5")
HUBBA = ("concrete", "#c5c1b6")
CHROME = ("chrome", "#c8d0d8")


def build():
    parts = []
    tops = [200 + round(k * 1300 / 7) for k in range(COUNT)]
    for k, top in enumerate(tops):
        y = -3000 + GOING * k + GOING // 2
        parts.append(s3d.material(s3d.at(
            s3d.box(f"plaza_concrete_step_{k + 1:02d}", STAIR_W, GOING, top),
            x=-400, y=y, z=0), *CONCRETE))
    parts.append(s3d.material(s3d.at(
        s3d.box("upper_plaza_landing", STAIR_W, 1200, 1500), x=-400, y=2400, z=0), *CONCRETE))

    rail_points = []
    for k, top in enumerate(tops):
        y0 = -3000 + GOING * k
        y1 = y0 + GOING
        outer0 = 900 + round(600 * (k / 8) ** 2)
        outer1 = 900 + round(600 * ((k + 1) / 8) ** 2)
        ledge_top = top + 362
        footprint = [(700, y0), (outer0, y0), (outer1, y1), (700, y1)]
        ledge = s3d.extrude(f"curved_hubba_segment_{k + 1:02d}", s3d.poly(footprint), ledge_top)
        parts.append(s3d.material(ledge, *HUBBA))
        rail_points.append((740, y0 + (10 if k == 0 else 0), ledge_top + 30))
        if k == COUNT - 1:
            rail_points.append((740, y1 - 10, ledge_top + 30))
    with s3d.facets(10):
        for k in range(COUNT):
            parts.append(s3d.material(s3d.wire(
                f"segmented_chrome_grind_trim_{k + 1:02d}",
                [rail_points[k], rail_points[k + 1]], 60), *CHROME))
    return s3d.assembly("c12_skate_stair_curved_hubba_3x6", *parts)
