"""Metric vehicle traffic signal with a three-lens head and curb-side mount."""
import sand3d as s3d
from urban_prop_kit import STEEL, DARK, RED_LIGHT, AMBER_LIGHT, GREEN_LIGHT, CONCRETE, prop_meta, at_box, at_cylinder, group, assembly

PIECE_META = prop_meta("urban_traffic_signal", "curb.signal_foundation", [450, 450], [500, 500, 5600], mountSide="curb; arm over lane only where recipe permits")
PIECE_META["no_collider"] = ["signal_red", "signal_amber", "signal_green"]


def build():
    base = s3d.material(at_box("traffic_base", 450, 450, 150), *CONCRETE)
    pole = s3d.material(at_cylinder("traffic_pole", 140, 5250, z=150), *STEEL)
    arm = s3d.material(at_box("traffic_arm", 1800, 120, 120, x=800, z=4980), *STEEL)
    head = s3d.material(at_box("traffic_head", 400, 280, 1050, x=1550, z=4050), *DARK)
    lenses = []
    for name, z, mat in (("signal_red", 4800, RED_LIGHT), ("signal_amber", 4450, AMBER_LIGHT), ("signal_green", 4100, GREEN_LIGHT)):
        lenses.append(s3d.material(at_box(name, 230, 35, 230, x=1550, y=-157, z=z), *mat))
    return assembly("urban_traffic_signal", base, pole, arm, head, *lenses)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_traffic_signal.glb")
