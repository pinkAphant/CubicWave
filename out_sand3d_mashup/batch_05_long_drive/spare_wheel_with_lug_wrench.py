"""Flat-lying spare wheel with a rusted four-way steel lug wrench resting across the rim (600x600x215 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#242527")
RIM = ("painted_metal", "#7A4F34")
WRENCH = ("steel", "#585D62")


def build():
    parts = []
    with s3d.facets(22):
        parts.append(s3d.material(s3d.tube("tire", 600, 350, 185), *TIRE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rim", 356, 155), *RIM), z=15))
        # 4-way cross lug wrench resting on top of the tire
        parts.append(s3d.at(s3d.material(s3d.cylinder("bar_a", 18, 430), *WRENCH), x=-215, z=196, ry=90, rz=22))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bar_b", 18, 430), *WRENCH), y=-215, z=196, rx=-90, rz=22))
        for sx, sy in ((-215, 0), (215, 0), (0, -215), (0, 215)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sock_{sx}_{sy}", 30, 36), *WRENCH), x=sx, y=sy, z=178))
    asm = s3d.assembly("spare_wheel_with_lug_wrench", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
