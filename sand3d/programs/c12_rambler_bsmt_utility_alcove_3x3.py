"""Walk-in basement mechanical alcove with a hinged breaker cover."""
import sand3d as s3d
from c12_rambler_common import box

CONCRETE = ("concrete", "#828480")
METAL = ("painted_metal", "#6f767d")
COPPER = ("copper", "#b87344")
BRASS = ("brass", "#d8a84e")
DARK = ("rubber", "#222428")
PIECE_META = {"colliderMode": "trimesh", "mass_kg": {"breaker_panel_door_hinge": 12.0}}


def build():
    parts = [box("floor_slab", 3000, 3000, 200, CONCRETE),
             box("rear_wall", 3000, 200, 2800, CONCRETE, y=1400, z=200),
             box("left_return", 200, 2600, 2800, CONCRETE, x=-1400, y=100, z=200),
             box("heater_pad", 800, 800, 80, CONCRETE, x=650, y=650, z=200)]
    cabinet = box("load_center_cabinet", 760, 160, 750, METAL, x=650, y=1240, z=1200)
    parts.append(cabinet)
    for row in range(6):
        for col in range(4):
            parts.append(box("breaker", 100, 30, 60, DARK, x=440 + col * 140, y=1140, z=1300 + row * 90))
    door = box("breaker_panel_door", 700, 30, 690, METAL, x=650, y=1120, z=1230)
    handle = box("breaker_cover_pull", 30, 30, 140, BRASS, x=940, y=1080, z=1500)
    leaf = s3d.group("breaker_cover", door, handle)
    s3d.joint("breaker_panel_door_hinge", leaf, on=s3d.bbox(cabinet, "-X-Y"), axis="Z", range=(0, 110))
    parts.append(leaf)
    for i, x in enumerate((-850, -600, -350)):
        parts.append(box(f"manifold_pipe_{i}", 70, 70, 2300, COPPER, x=x, y=1220, z=200))
        with s3d.facets(10):
            wheel = s3d.material(s3d.at(s3d.cylinder(f"shutoff_wheel_{i}", 220, 30), x=x, y=1150, z=1200, rx=90, anchor="center"), *BRASS)
        parts.append(wheel)
    return s3d.assembly("c12_rambler_bsmt_utility_alcove_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_bsmt_utility_alcove_3x3.glb")
