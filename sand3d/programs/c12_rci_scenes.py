"""Coherent zone assemblies demonstrating the RCI pieces working together."""
from __future__ import annotations

import sand3d as s3d
from c12_rci_builder import build_shape

LAYOUTS = {
    "residential": [
        ("shack_3x6", -15000, -6000, "shack"),
        ("cottage_6x6", -7500, -6000, "cottage"),
        ("loot_house_6x9", 1500, -6000, "loot_house"),
        ("row_house_3x6", 9000, -6000, "row_a"),
        ("row_house_3x6", 12000, -6000, "row_b"),
        ("apartment_core_12x12", 0, 10500, "apartment"),
    ],
    "commercial": [
        ("shop_6x9", -10500, -6000, "shop"),
        ("diner_9x12", 0, -6000, "diner"),
        ("office_floor_12x12", 9000, 7500, "office"),
        ("service_frontage_6x3", -10500, 6000, "service"),
    ],
    "industrial": [
        ("workshop_9x12", -12000, -6000, "workshop"),
        ("warehouse_12x18", 0, -9000, "warehouse"),
        ("loading_dock_6x3", 12000, -6000, "loading_dock"),
        ("utility_pad_6x6", -9000, 10500, "utility"),
        ("silo_service_corner_6x6", 3000, 10500, "silo"),
    ],
}


def _put(shape, variant, namespace, x, y, yaw=0):
    obj = build_shape(shape, variant, namespace=namespace)
    if yaw:
        s3d.at(obj, rz=yaw)
    faces = {side: s3d.bbox(obj, side).origin
             for side in ("-X", "+X", "-Y", "+Y", "-Z")}
    cx = (faces["+X"][0] + faces["-X"][0]) / 2
    cy = (faces["+Y"][1] + faces["-Y"][1]) / 2
    return s3d.transform(obj, x=x - cx, y=y - cy, z=-faces["-Z"][2])


def build_zone_scene(zone, variant="medium"):
    parts = [_put(shape, variant, namespace, x, y)
             for shape, x, y, namespace in LAYOUTS[zone]]
    return s3d.assembly(f"c12_rci_{zone}_{variant}_block", *parts)
