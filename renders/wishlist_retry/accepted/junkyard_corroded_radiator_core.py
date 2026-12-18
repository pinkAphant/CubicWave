"""Corroded brass-and-copper car radiator with finned core and bent inlet neck."""
import sand3d as s3d

COPPER = ("copper", "#7A5842")
BRASS = ("brass", "#8E7648")


def build():
    parts = []
    # Copper finned core seated on bottom brass tank at z=0
    with s3d.facets(10):
        bot_tank = s3d.at(
            s3d.material(s3d.box("radiator_bottom_tank", 740, 140, 48), *BRASS),
            z=0,
        )
        core = s3d.at(
            s3d.material(s3d.box("radiator_copper_core", 700, 104, 444), *COPPER),
            z=48,
        )
        top_tank = s3d.at(
            s3d.material(s3d.box("radiator_top_tank", 740, 140, 48), *BRASS),
            z=492,
        )
        parts.extend([bot_tank, core, top_tank])

        # Vertical cooling fins across front and back of core
        for i in range(9):
            fx = -300 + i * 75
            fin_f = s3d.at(
                s3d.material(s3d.box(f"core_fin_f_{i}", 14, 18, 444), *BRASS),
                x=fx,
                y=-60,
                z=48,
            )
            fin_b = s3d.at(
                s3d.material(s3d.box(f"core_fin_b_{i}", 14, 18, 444), *BRASS),
                x=fx,
                y=60,
                z=48,
            )
            parts.extend([fin_f, fin_b])

        # Bent inlet neck on top tank
        neck = s3d.at(
            s3d.material(s3d.cylinder("radiator_inlet_neck", 56, 120), *BRASS),
            x=-240,
            z=540,
        )
        neck_elbow = s3d.at(
            s3d.material(s3d.cylinder("radiator_inlet_elbow", 56, 90), *BRASS),
            x=-240,
            y=45,
            z=620,
            rx=90,
        )
        parts.extend([neck, neck_elbow])

    return s3d.assembly("junkyard_corroded_radiator_core", *parts)
