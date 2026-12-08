"""Ergonomic upright S-curved dual-end silicone massager."""
import sand3d as s3d

WIDTH = 58
DEPTH = 92
HEIGHT = 340
SILICONE = ("rubber", "#7A54A8")
CHROME = ("chrome", "#D6DCE2")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.material(s3d.wire("s_curve_contoured_body", [(0, 0, 20), (0, 12, 60), (0, 22, 105), (0, 15, 150), (0, -8, 200), (0, -28, 250), (0, -20, 294)], 42), *SILICONE)
        tip = s3d.at(s3d.material(s3d.sphere("broad_rounded_massage_tip", 58), *SILICONE), y=-18, z=294)
        parts.extend([body, tip])
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chrome_control_button_{i}", 10, 10), *CHROME), x=-24, y=8, z=116 + i * 20, ry=90))
    return s3d.assembly("massager_scurve_wand", *parts)
