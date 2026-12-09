"""Stylized low-poly truss rig (led wall support) seated at z=0 (2800x1100x2900 mm)."""
import sand3d as s3d

STEEL = ("steel", "#34383E")
LED = ("plastic", "#14181E")
LIGHT = ("light", "#38E8FF")
TRIM = ("painted_metal", "#D8DEE6")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 120, 1100, 80), *STEEL), x=-1340, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 120, 1100, 80), *STEEL), x=1340, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 90, 90, 2820), *STEEL), x=-1340, y=490, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 90, 90, 2820), *STEEL), x=1340, y=490, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam", 2800, 90, 90), *STEEL), y=490, z=2810))
    parts.append(s3d.at(s3d.material(s3d.box("brace_l", 60, 60, 1400), *STEEL), x=-1340, y=220, z=80, rx=28))
    parts.append(s3d.at(s3d.material(s3d.box("brace_r", 60, 60, 1400), *STEEL), x=1340, y=220, z=80, rx=28))
    parts.append(s3d.at(s3d.material(s3d.box("led_wall", 2600, 120, 1600), *LED), y=380, z=950))
    parts.append(s3d.at(s3d.material(s3d.box("led_glow", 2480, 20, 1480), *LIGHT), y=314, z=1010))
    return s3d.assembly("ev_truss_rig_led_wall_support", *parts)
