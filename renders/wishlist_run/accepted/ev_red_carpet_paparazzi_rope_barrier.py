"""Stylized low-poly red carpet with 3 chrome ball-top stanchions and velvet ropes."""
import sand3d as s3d

CHROME = ("chrome", "#D6DCE4")
VELVET = ("velvet", "#B81C24")
CARPET = ("velvet", "#9E1820")

WIDTH = 2200
DEPTH = 420
HEIGHT = 980


def build():
    parts = []
    # Red carpet runner seated at z=0
    runner = s3d.at(s3d.material(s3d.box("red_carpet_runner", WIDTH, DEPTH, 16), *CARPET), z=0)
    parts.append(runner)

    # 3 chrome ball-top stanchions (z=16..980)
    with s3d.facets(8):
        for idx, sx in enumerate((-1020, 0, 1020)):
            base = s3d.at(s3d.material(s3d.cone(f"stanchion_base_{idx}", 140, 40, d2=60), *CHROME), x=sx, y=140, z=16)
            pole = s3d.at(s3d.material(s3d.cylinder(f"stanchion_pole_{idx}", 36, 880), *CHROME), x=sx, y=140, z=56)
            ball = s3d.at(s3d.material(s3d.sphere(f"stanchion_ball_{idx}", 76), *CHROME), x=sx, y=140, z=904)
            parts.extend([base, pole, ball])

    # Two swooping velvet ropes connecting stanchions along front edge (y=140)
    with s3d.facets(6):
        for r_idx, (x0, x1) in enumerate(((-1020, 0), (0, 1020))):
            rope = s3d.wire(
                f"velvet_rope_{r_idx}",
                [(x0, 140, 820), (x0 + (x1 - x0) // 2, 140, 720), (x1, 140, 820)],
                28,
            )
            parts.append(s3d.material(rope, *VELVET))

    return s3d.assembly("ev_red_carpet_paparazzi_rope_barrier", *parts)
