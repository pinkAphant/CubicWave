"""Rear patio wall with fixed glazing and a sliding right-hand panel."""
import sand3d as s3d
from c12_rambler_common import box, wall_frame, framed_leaf

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f4f2ec")
ALUMINIUM = ("aluminium", "#32373d")
GLASS = ("glass", "#a4d5f0")
PIECE_META = {"mass_kg": {"patio_slider_door_slide": 42.0}}


def build():
    parts = wall_frame("patio", 3000, 240, 3000, 1800, 2100, PINE, BIRCH)
    parts.extend((box("lower_track", 1800, 80, 40, ALUMINIUM),
                  box("upper_track", 1800, 80, 50, ALUMINIUM, z=2050),
                  box("fixed_left_glass", 760, 20, 1840, GLASS, x=-440, z=130, opacity=0.48)))
    for x in (-860, -20):
        parts.append(box("fixed_panel_stile", 60, 70, 2020, ALUMINIUM, x=x, z=40))
    slider = framed_leaf("patio_slider", 840, 2020, ALUMINIUM, GLASS, x=440, z=50)
    pull = box("patio_vertical_pull", 40, 40, 300, ALUMINIUM, x=90, y=-60, z=900)
    leaf = s3d.group("patio_slider_door", slider, pull)
    s3d.joint("patio_slider_door_slide", leaf, on=s3d.bbox(parts[4], "-Z"), kind="prismatic", axis="X", range=(-860, 0))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_wall_back_patio_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_wall_back_patio_3x3.glb")
