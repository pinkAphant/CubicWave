"""Aerodynamic wraparound sport sunglasses with iridescent visor lenses."""
import sand3d as s3d

FRAME = ("plastic", "#24262B")
LENS = ("glass", "#42C8E8")
TIPS = ("rubber", "#E05A24")

WIDTH = 144
DEPTH = 46
HEIGHT = 46


def build():
    parts = []
    # Central nose bridge seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("nose_bridge", 22, 10, 14), *FRAME), y=-18, z=0))
    # Left and right wraparound lens panels
    parts.append(s3d.at(s3d.material(s3d.box("visor_lens_left", 62, 10, 34), *LENS), x=-35, y=-12, z=12, rz=14))
    parts.append(s3d.at(s3d.material(s3d.box("visor_lens_right", 62, 10, 34), *LENS), x=35, y=-12, z=12, rz=-14))
    # Top brow bar
    parts.append(s3d.at(s3d.material(s3d.box("brow_bar", WIDTH, 10, 10), *FRAME), y=-10, z=36))
    # Sweeping temple arms + rubber tips
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"temple_arm_{side}", 10, 120, 10), *FRAME), x=sx * 67, y=42, z=26))
        parts.append(s3d.at(s3d.material(s3d.box(f"rubber_tip_{side}", 12, 22, 12), *TIPS), x=sx * 66, y=93, z=18))
    return s3d.assembly("sunglasses_sport_wrap", *parts)
