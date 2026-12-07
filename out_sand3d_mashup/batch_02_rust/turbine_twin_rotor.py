"""Cross-arm twin-rotor wind turbine with dual synchronized nacelles 2800x1400x3800 mm."""
import sand3d as s3d

TOWER = ("steel", "#3E444A")
ARM = ("brushed_steel", "#6A727A")
BLADE = ("painted_metal", "#C8CCD0")
HUB = ("painted_metal", "#8A3E2A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad", 1200, 1200, 120), *TOWER), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_mast", 280, 2980), *TOWER), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("cross_arm", 2200, 160, 160), *ARM), z=3040))
    for sx in (-1020, 1020):
        parts.append(s3d.at(s3d.material(s3d.box(f"nacelle_{sx}", 240, 560, 240), *HUB), x=sx, z=3000))
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_v_{sx}", 120, 36, 1360), *BLADE), x=sx, y=-310, z=2440))
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_h_{sx}", 1360, 36, 120), *BLADE), x=sx, y=-310, z=3060))
    return s3d.assembly("turbine_twin_rotor", *parts)
