"""Upright 31-inch mud-terrain knobby spare tire on deep-dish black steelie (760x265x760 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#1F2123")
RIM = ("painted_metal", "#2B2E32")
RUST = ("steel", "#6B422B")


def build():
    parts = []
    r = 380
    with s3d.facets(24):
        tire = s3d.at(s3d.material(s3d.tube("mud_tire", 740, 410, 265), *TIRE), y=132, z=r, rx=90)
        parts.append(tire)
        rim = s3d.at(s3d.material(s3d.tube("deep_rim", 420, 385, 220), *RIM), y=110, z=r, rx=90)
        parts.append(rim)
        dish = s3d.at(s3d.material(s3d.cylinder("rim_face", 392, 24), *RIM), y=-35, z=r, rx=90)
        parts.append(dish)
        hub = s3d.at(s3d.material(s3d.cylinder("hub_cap", 110, 48), *RUST), y=-55, z=r, rx=90)
        parts.append(hub)
    # 16 chunky mud-terrain tread lugs around circumference
    import math
    for i in range(16):
        ang = i * (360.0 / 16.0)
        rad = math.radians(ang)
        lx = math.cos(rad) * 368
        lz = r + math.sin(rad) * 368
        lug = s3d.material(s3d.box(f"tread_{i}", 24, 245, 58), *TIRE)
        parts.append(s3d.at(lug, x=lx, y=0, z=lz - 29, ry=-ang))
    asm = s3d.assembly("spare_wheel_offroad_upright", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
