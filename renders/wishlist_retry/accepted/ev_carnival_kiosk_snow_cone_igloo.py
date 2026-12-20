"""Stylized low-poly carnival snow-cone igloo kiosk (1450x1450x2400mm)."""
import sand3d as s3d

PLASTIC = ("plastic", "#E8F2F8")
BLUE = ("painted_metal", "#3898D8")
SYRUP = [
    ("cherry", ("painted_metal", "#D42626")),
    ("lime", ("painted_metal", "#2E9E4F")),
    ("blue", ("painted_metal", "#2A68C8")),
    ("grape", ("painted_metal", "#7A38A8")),
    ("lemon", ("painted_metal", "#E8C828")),
    ("orange", ("painted_metal", "#E87228")),
]


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("igloo_base", 1450, 180), *BLUE), x=0, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("igloo_dome", 1380, 1250), *PLASTIC), x=0, y=0, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("counter_shelf", 1420, 60), *BLUE), x=0, y=-480, z=760))
        for i, (sname, mat) in enumerate(SYRUP):
            sx = -220 + i * 88
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"syrup_{sname}", 64, 220), *mat), x=sx, y=-520, z=820))
    return s3d.assembly("ev_carnival_kiosk_snow_cone_igloo", *parts)
