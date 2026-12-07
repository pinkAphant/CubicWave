"""Stacked pair of deep-hat chrome semi-truck wheel simulators with lug-nut domes (510x510x315 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#585D62")


def build():
    parts = []
    with s3d.facets(24):
        for i in range(2):
            bz = i * 145
            parts.append(s3d.at(s3d.material(s3d.cone(f"sim_{i}", 505, 165, d2=280), *CHROME), z=bz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hat_{i}", 215, 55), *CHROME), z=bz + 115))
            for ang in range(0, 360, 45):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"lug_{i}_{ang}", 26, 30), *STEEL), x=142, z=bz + 135, rz=ang))
    asm = s3d.assembly("hubcap_stack_truck_simulators", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
