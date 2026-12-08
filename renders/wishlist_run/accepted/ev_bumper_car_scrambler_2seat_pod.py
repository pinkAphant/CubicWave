"""Tubular steel caged 2-seater fairground scrambler pod with locking safety bar (1320x1480x1260 mm)."""
import sand3d as s3d

STEEL = ("steel", "#C8CFD6")
RED = ("painted_metal", "#D84228")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-520, 520):
            for sy in (-420, 420):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 240, 110), *RUBBER), x=sx, y=sy, z=120, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("pod_floor", 1160, 1320, 60), *STEEL), z=180))
        # Tubular steel cage arches
        for sy in (-560, 0, 560):
            parts.append(s3d.at(s3d.material(s3d.box(f"cage_post_f_{sy}", 44, 44, 960), *STEEL), x=-540, y=sy, z=240))
            parts.append(s3d.at(s3d.material(s3d.box(f"cage_post_b_{sy}", 44, 44, 960), *STEEL), x=540, y=sy, z=240))
        parts.append(s3d.at(s3d.material(s3d.box("cage_top_l", 44, 1320, 44), *STEEL), x=-540, z=1200))
        parts.append(s3d.at(s3d.material(s3d.box("cage_top_r", 44, 1320, 44), *STEEL), x=540, z=1200))
        parts.append(s3d.at(s3d.material(s3d.box("cage_top_f", 1124, 44, 44), *STEEL), y=-638, z=1200))
        parts.append(s3d.at(s3d.material(s3d.box("cage_top_b", 1124, 44, 44), *STEEL), y=638, z=1200))
        # Twin bucket seats + locking safety bar
        for sy in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"seat_{sy}", 520, 460, 120), *RED), y=sy, z=240))
            parts.append(s3d.at(s3d.material(s3d.box(f"seatback_{sy}", 520, 100, 520), *RED), y=sy + 180, z=360))
        parts.append(s3d.at(s3d.material(s3d.box("safety_bar", 1040, 44, 44), *CHROME), y=-120, z=680))
        parts.append(s3d.at(s3d.material(s3d.box("safety_post_l", 36, 36, 440), *CHROME), x=-480, y=-120, z=240))
        parts.append(s3d.at(s3d.material(s3d.box("safety_post_r", 36, 36, 440), *CHROME), x=480, y=-120, z=240))
    return s3d.assembly("ev_bumper_car_scrambler_2seat_pod", *parts)
