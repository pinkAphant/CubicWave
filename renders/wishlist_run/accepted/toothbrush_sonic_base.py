"""Sonic electric toothbrush standing in its inductive charger puck."""
import sand3d as s3d

WHITE = ("plastic", "#F0F2F5")
BLUE = ("painted_metal", "#3888C8")
GREEN = ("light", "#48E088")
BRISTLE = ("plastic", "#E8F4FA")


def build():
    parts = []
    with s3d.facets(20):
        puck = s3d.at(s3d.material(s3d.cylinder("charger_puck", 64, 16), *WHITE), z=0)
        parts.append(puck)
        handle = s3d.at(s3d.material(s3d.cone("tapered_handle", 42, 170, d2=28), *BLUE), z=16)
        parts.append(handle)
        for i in range(3):
            bar = s3d.at(s3d.material(s3d.box(f"battery_bar_{i}", 16, 10, 10), *GREEN), y=-18, z=60 + i * 22)
            parts.append(bar)
        neck = s3d.at(s3d.material(s3d.cylinder("brush_neck", 16, 42), *WHITE), z=186)
        parts.append(neck)
        head = s3d.at(s3d.material(s3d.box("brush_head", 18, 14, 34), *WHITE), z=211)
        parts.append(head)
        bristles = s3d.at(s3d.material(s3d.box("bristle_pad", 14, 10, 26), *BRISTLE), y=-10, z=215)
        parts.append(bristles)
    return s3d.assembly("toothbrush_sonic_base", *parts)
