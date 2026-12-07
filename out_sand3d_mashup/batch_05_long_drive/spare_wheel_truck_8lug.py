"""Heavy desert truck 8-lug split-rim tire with lock ring and deep hub (840x840x280 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#1E2022")
RIM_GREY = ("painted_metal", "#5E6266")
LOCK_RING = ("steel", "#7D4C30")


def build():
    parts = []
    with s3d.facets(24):
        parts.append(s3d.material(s3d.tube("truck_tire", 840, 490, 280), *TIRE))
        parts.append(s3d.at(s3d.material(s3d.torus("shoulder_b", 665, 58), *TIRE), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("shoulder_t", 665, 58), *TIRE), z=222))
        parts.append(s3d.at(s3d.material(s3d.cylinder("split_rim", 498, 230), *RIM_GREY), z=25))
        parts.append(s3d.at(s3d.material(s3d.torus("lock_ring", 475, 22), *LOCK_RING), z=242))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub_boss", 180, 56), *LOCK_RING), z=224))
        for ang in range(0, 360, 45):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lug_{ang}", 26, 24), *LOCK_RING), x=135, z=250, rz=ang))
    asm = s3d.assembly("spare_wheel_truck_8lug", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
