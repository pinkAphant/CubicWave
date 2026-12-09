"""Walk-through Valentine balloon arch with twin water-filled base plates."""
import math
import sand3d as s3d

METAL = ("painted_metal", "#EAE4DC")
RED = ("glossy_plastic", "#D81E42")
PINK = ("glossy_plastic", "#F498B8")
WHITE = ("glossy_plastic", "#F8F4EE")

WIDTH = 2200
DEPTH = 480
HEIGHT = 2350


def build():
    parts = []
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            plate = s3d.at(
                s3d.material(s3d.cylinder(f"water_base_plate_{side}", 480, 40), *METAL),
                x=sx * 860,
                y=0,
                z=0,
            )
            parts.append(plate)

    # 40 alternating spheres along a 180-degree arch (20 per side)
    for i in range(40):
        theta = math.pi * i / 39.0
        x = round(-1020 * math.cos(theta))
        z = round(1330 + 1020 * math.sin(theta))
        mat = [RED, PINK, WHITE][i % 3]
        with s3d.facets(6):
            sphere = s3d.at(
                s3d.material(s3d.sphere(f"arch_balloon_{i:02d}", 160), *mat),
                x=x,
                y=0,
                z=z - 80,
            )
            parts.append(sphere)

    return s3d.assembly("sd_balloon_bouquet_heart_balloon_arch_gate", *parts)
