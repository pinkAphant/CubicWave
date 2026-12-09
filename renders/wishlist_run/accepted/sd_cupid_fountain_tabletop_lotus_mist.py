"""Tabletop rose-quartz romantic water fountain with lotus petals and pink glow."""
import sand3d as s3d

WIDTH = 340
DEPTH = 340
HEIGHT = 380

MARBLE = ("marble", "#EAE6E0")
CERAMIC = ("ceramic", "#F2C8D4")
WATER = ("water", "#7ED4EC")
GLOW = ("light", "#FF78A8")


def build():
    parts = []
    with s3d.facets(10):
        # Marble base bowl (z=0..110)
        base_bowl = s3d.at(
            s3d.material(s3d.cone("marble_base_bowl", 340, 110, d2=260), *MARBLE),
            z=0,
        )
        # Water pool inside base bowl (z=90..120)
        pool = s3d.at(
            s3d.material(s3d.cylinder("base_water_pool", 240, 30), *WATER),
            z=90,
        )
        # Central marble pedestal (z=110..220)
        pedestal = s3d.at(
            s3d.material(s3d.cylinder("marble_pedestal", 96, 110), *MARBLE),
            z=110,
        )
        # Upper ceramic lotus cup (z=220..280)
        upper_cup = s3d.at(
            s3d.material(s3d.cone("lotus_upper_cup", 110, 60, d2=220), *CERAMIC),
            z=220,
        )
        # Upper water pool (z=260..290)
        upper_water = s3d.at(
            s3d.material(s3d.cylinder("upper_water_pool", 200, 30), *WATER),
            z=260,
        )
        # Glowing pink heart/water spout (z=290..380)
        spout = s3d.at(
            s3d.material(s3d.cone("glow_lotus_spout", 70, 90, d2=20), *GLOW),
            z=290,
        )

        parts.extend([base_bowl, pool, pedestal, upper_cup, upper_water, spout])

        # 6 ceramic lotus petals around base rim (z=60..140)
        for i in range(6):
            petal = s3d.at(
                s3d.material(s3d.cone(f"lotus_petal_{i}", 64, 80, d2=24), *CERAMIC),
                x=0,
                y=148,
                z=60,
                rx=-18,
                rz=i * 60,
            )
            parts.append(petal)

    return s3d.assembly("sd_cupid_fountain_tabletop_lotus_mist", *parts)
