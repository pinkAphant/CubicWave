"""Spiraled blue-and-white Bavarian maibaum maypole (560x560x2950 mm)."""
import sand3d as s3d

BLUE = ("painted_metal", "#2868C4")
WHITE = ("painted_metal", "#F4F6FA")
IRON = ("steel", "#2A2E34")
PINE = ("leaf", "#2E6B34")
BARK = ("bark", "#5A3B22")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plinth", 560, 140), *BARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole_main", 110, 2740), *BLUE), z=140))
        for i in range(10):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spiral_band_{i}", 124, 70), *WHITE), z=260 + i * 240, rz=i * 36))
        parts.append(s3d.at(s3d.material(s3d.sphere("maypole_finial", 110), *WHITE), z=2840))
    parts.append(s3d.at(s3d.material(s3d.box("wreath_ring", 240, 240, 60), *PINE), z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("sign_plate", 220, 24, 120), *IRON), y=-64, z=1420))
    return s3d.assembly("wf_euro_bavarian_maypole", *parts)
