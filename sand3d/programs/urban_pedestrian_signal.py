"""Metric pedestrian signal with accessible pushbutton at 1000 mm."""
import sand3d as s3d
from urban_prop_kit import STEEL, DARK, GREEN_LIGHT, YELLOW, CONCRETE, prop_meta, at_box, at_cylinder, assembly

PIECE_META = prop_meta("urban_pedestrian_signal", "sidewalk.pedestrian_signal", [400, 400], [450, 450, 3400], pushbuttonHeightMm=1000)
PIECE_META["no_collider"] = ["pedestrian_walk_lens"]


def build():
    base = s3d.material(at_box("pedestrian_base", 400, 400, 150), *CONCRETE)
    pole = s3d.material(at_cylinder("pedestrian_pole", 120, 3050, z=150), *STEEL)
    head = s3d.material(at_box("pedestrian_head", 480, 260, 620, z=2440), *DARK)
    lens = s3d.material(at_box("pedestrian_walk_lens", 260, 30, 300, y=-145, z=2580), *GREEN_LIGHT)
    button_box = s3d.material(at_box("pushbutton_box", 180, 140, 220, y=-80, z=900), *YELLOW)
    return assembly("urban_pedestrian_signal", base, pole, head, lens, button_box)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_pedestrian_signal.glb")
