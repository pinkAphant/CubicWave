"""Marigold-spiral wrapped festival column with fluted concrete pillar."""
import sand3d as s3d

CONCRETE = ("concrete", "#D6CFC2")
MARIGOLD = ("plastic", "#F58A14")
GOLD = ("plastic", "#FFC828")

WIDTH = 460
DEPTH = 460
HEIGHT = 2400


def build():
    parts = []
    with s3d.facets(8):
        # Base plinth seated at z=0
        plinth = s3d.at(
            s3d.material(s3d.box("pillar_plinth", WIDTH, WIDTH, 140), *CONCRETE),
            z=0,
        )
        # Fluted concrete pillar shaft (z=140..2160)
        shaft = s3d.at(
            s3d.material(s3d.cylinder("pillar_shaft", 320, 2020), *CONCRETE),
            z=140,
        )
        # Capital block (z=2160..2400)
        capital = s3d.at(
            s3d.material(s3d.box("pillar_capital", 420, 420, 240), *CONCRETE),
            z=2160,
        )
        parts.extend([plinth, shaft, capital])

        # Spiraling marigold garlands wrapped around the shaft
        for i in range(12):
            ang = i * 30
            z_pos = 220 + i * 155
            r_pos = 165
            import math
            rad = math.radians(ang)
            fx = int(round(r_pos * math.cos(rad)))
            fy = int(round(r_pos * math.sin(rad)))
            mat = MARIGOLD if i % 2 == 0 else GOLD
            flower = s3d.at(
                s3d.material(s3d.sphere(f"marigold_bud_{i}", 110), *mat),
                x=fx,
                y=fy,
                z=z_pos,
            )
            parts.append(flower)

    return s3d.assembly("wf_holi_marigold_pillar_wrap", *parts)
