"""1000-lb rotating engine assembly stand seated at z=0 (820x940x920 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # T-base on swivel casters
    for sx in (-320, 320):
        for sy in (-320, 320):
            with s3d.facets(8):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 90, 60), *RUBBER), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_x", 820, 90, 60), *RED), y=-320, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("base_y", 90, 940, 60), *RED), x=-320, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("base_y2", 90, 940, 60), *RED), x=320, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("base_hub", 220, 220, 60), *RED), z=60))
    # Angled upright post
    parts.append(s3d.at(s3d.material(s3d.box("post", 90, 90, 700), *RED), y=120, z=120, rx=-8))
    # 4-arm steel mounting head on rotating joint
    head = []
    head.append(s3d.at(s3d.material(s3d.box("head_hub", 140, 140, 120), *STEEL), y=-60, z=740))
    for sx in (-220, 220):
        head.append(s3d.at(s3d.material(s3d.box(f"arm_x_{sx}", 300, 60, 60), *STEEL), x=sx, y=-60, z=770))
    for sy in (-220, 220):
        head.append(s3d.at(s3d.material(s3d.box(f"arm_y_{sy}", 60, 300, 60), *STEEL), y=sy - 60, z=770))
    head_grp = s3d.group("head_rotate_group", *head)
    s3d.joint("head_rotate", head_grp, on=s3d.bbox(parts[5], "+Z"), kind="revolute", axis="Z", range=(0, 360))
    parts.append(head_grp)
    return s3d.assembly("shop_rotating_engine_stand", *parts)
