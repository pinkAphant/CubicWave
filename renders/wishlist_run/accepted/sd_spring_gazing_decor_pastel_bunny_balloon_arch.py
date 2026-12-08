"""Pastel Easter bunny-ear balloon arch with twin weighted base stands (2100x460x2250 mm)."""
import math
import sand3d as s3d

WHITE = ("plastic", "#EAE6EC")
PINK = ("glossy_plastic", "#F4A8C8")
BLUE = ("glossy_plastic", "#98D8F4")
YELLOW = ("glossy_plastic", "#F4E268")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"base_stand_{sx}", 220, 120), *WHITE), x=sx * 940, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"base_neck_{sx}", 60, 120), *WHITE), x=sx * 940, z=120))
            for i in range(9):
                t = i / 8.0
                ang = math.pi * (1.0 - t)
                bx = round(940 * math.cos(ang))
                bz = round(240 + 1010 * math.sin(ang))
                mat = PINK if i % 3 == 0 else (BLUE if i % 3 == 1 else YELLOW)
                parts.append(s3d.at(s3d.material(s3d.sphere(f"arch_balloon_{sx}_{i}", 130), *mat), x=bx, z=bz))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ear_loop_{sx}", 150), *PINK), x=sx * 940, z=2175))
    return s3d.assembly("sd_spring_gazing_decor_pastel_bunny_balloon_arch", *parts)
