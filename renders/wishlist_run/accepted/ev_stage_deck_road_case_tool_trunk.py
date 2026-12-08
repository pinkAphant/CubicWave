"""Stylized low-poly stage deck (road case tool trunk) seated at z=0: latched painted_metal production workbox on heavy casters with hinged front drawer stack and steel handles."""
import sand3d as s3d

BLUE = ("painted_metal", "#204878")
STEEL = ("steel", "#3A4048")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-520, 520):
            for sy in (-250, 250):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 90, 60), *RUBBER), x=sx, y=sy, z=0))
    parts.append(s3d.material(s3d.at(s3d.box("trunk_body", 1180, 640, 620), z=60), *BLUE))
    parts.append(s3d.material(s3d.at(s3d.box("trunk_lid", 1180, 640, 140), z=680), *BLUE))
    for sx in (-300, 300):
        parts.append(s3d.material(s3d.at(s3d.box(f"latch_{sx}", 60, 30, 120), x=sx, y=-335, z=620), *CHROME))
    for sy in (-200, 200):
        parts.append(s3d.material(s3d.at(s3d.box(f"handle_{sy}", 40, 160, 40), x=610, y=sy, z=400), *STEEL))
    return s3d.assembly("ev_stage_deck_road_case_tool_trunk", *parts)
