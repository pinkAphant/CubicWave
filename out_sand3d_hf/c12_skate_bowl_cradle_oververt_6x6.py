"""Hero open-front over-vert concrete cradle with faceted shell, buttresses and steel lip."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 6000, 6000, 3600
CONCRETE = ("concrete", "#d6d2c6")
STEEL = ("steel", "#757d86")


def build():
    floor = s3d.material(s3d.box("two_hundred_mm_bowl_floor", WIDTH, DEPTH, 200), *CONCRETE)
    outer = [(3000, 200), (2940, 900), (2700, 1900), (2250, 2750), (1600, 3350), (800, 3560), (0, 3600)]
    inner = [(0, 3400), (800, 3360), (1500, 3180), (2080, 2640), (2500, 1850), (2740, 900), (2800, 200)]
    with s3d.facets(12):
        shell = s3d.revolve("twelve_segment_oververt_half_dome_shell", s3d.poly(outer + inner), angle=180)
        parts = [floor, s3d.material(shell, *CONCRETE)]
        for i, angle in enumerate((35, 90, 145)):
            a = math.radians(angle)
            rib_points = [
                (round(2860 * math.cos(a)), round(2860 * math.sin(a)), 200),
                (round(2760 * math.cos(a)), round(2760 * math.sin(a)), 1500),
                (round(2050 * math.cos(a)), round(2050 * math.sin(a)), 2900),
                (round(1200 * math.cos(a)), round(1200 * math.sin(a)), 3460),
            ]
            parts.append(s3d.material(s3d.wire(f"cast_concrete_buttress_rib_{i + 1}", rib_points, 180), *CONCRETE))
        lip_points = [(max(-2920, min(2920, x)), 0, z - 40) for x, z in reversed(outer)]
        parts.append(s3d.material(s3d.wire("heavy_steel_open_front_arch_coping", lip_points, 80), *STEEL))
    return s3d.assembly("c12_skate_bowl_cradle_oververt_6x6", *parts)
