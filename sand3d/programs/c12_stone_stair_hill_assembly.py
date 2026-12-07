"""Two-flight stone beach-stair switchback with supported 3 m and 6 m landings."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sand3d as s3d
import c12_stone_stair_3x6 as stair
import c12_stone_stair_rail as stair_rail
import c12_stone_stair_end_pad as end_pad
import c12_stone_stair_footing as footing
import c12_stone_landing_3x3 as landing
import c12_stone_landing_rail as landing_rail

TOP_CIRCULATION_HEIGHT_MM = 6000
_MODULES = {
    "c12_stone_stair_3x6": stair,
    "c12_stone_stair_rail": stair_rail,
    "c12_stone_stair_end_pad": end_pad,
    "c12_stone_stair_footing": footing,
    "c12_stone_landing_3x3": landing,
    "c12_stone_landing_rail": landing_rail,
}


def placements():
    """Exact origins, not bbox-nudged poses; yaw units are 30-degree steps."""
    out = [
        {"id": "c12_stone_stair_3x6", "position_mm": (0, 0, 0), "yaw": 0, "role": "lower_flight"},
        {"id": "c12_stone_stair_3x6", "position_mm": (3000, 3000, 3000), "yaw": 6, "role": "upper_flight"},
        {"id": "c12_stone_stair_rail", "position_mm": (0, 0, 0), "yaw": 0, "role": "lower_rails"},
        {"id": "c12_stone_stair_rail", "position_mm": (3000, 3000, 3000), "yaw": 6, "role": "upper_rails"},
        {"id": "c12_stone_stair_end_pad", "position_mm": (0, -3000, 0), "yaw": 0, "role": "ground_entry"},
        {"id": "c12_stone_landing_3x3", "position_mm": (0, 4500, 2400), "yaw": 0, "role": "mid_arrival"},
        {"id": "c12_stone_landing_3x3", "position_mm": (3000, 4500, 2400), "yaw": 0, "role": "mid_departure"},
        {"id": "c12_stone_landing_3x3", "position_mm": (3000, -1500, 5400), "yaw": 0, "role": "top_beach"},
        {"id": "c12_stone_landing_rail", "position_mm": (0, 6000, 3000), "yaw": 0, "role": "mid_rear_guard"},
        {"id": "c12_stone_landing_rail", "position_mm": (-1500, 4500, 3000), "yaw": 3, "role": "mid_left_guard"},
        {"id": "c12_stone_landing_rail", "position_mm": (4500, 4500, 3000), "yaw": 3, "role": "mid_right_guard"},
        {"id": "c12_stone_landing_rail", "position_mm": (3000, -3000, 6000), "yaw": 0, "role": "top_rear_guard"},
        {"id": "c12_stone_landing_rail", "position_mm": (1500, -1500, 6000), "yaw": 3, "role": "top_left_guard"},
        {"id": "c12_stone_landing_rail", "position_mm": (4500, -1500, 6000), "yaw": 3, "role": "top_right_guard"},
    ]
    for x, y, levels, role in ((0, 4500, 4, "mid_arrival"),
                                (3000, 4500, 4, "mid_departure"),
                                (3000, -1500, 9, "top_beach")):
        for level in range(levels):
            out.append({"id": "c12_stone_stair_footing",
                        "position_mm": (x, y, level * 600), "yaw": 0,
                        "role": f"{role}_footing_{level}"})
    return out


def support_intervals():
    return [
        {"role": "mid_arrival", "bottom_mm": 0, "top_mm": 2400},
        {"role": "mid_departure", "bottom_mm": 0, "top_mm": 2400},
        {"role": "top_beach", "bottom_mm": 0, "top_mm": 5400},
        {"role": "upper_flight_bottom", "bottom_mm": 2400, "top_mm": 3000},
        {"role": "upper_flight_top", "bottom_mm": 5400, "top_mm": 6000},
    ]


def build():
    parts = []
    for placement in placements():
        obj = _MODULES[placement["id"]].build()
        x, y, z = placement["position_mm"]
        s3d.at(obj, rz=placement["yaw"] * 30, x=x, y=y, z=z)
        parts.append(obj)
    return s3d.assembly("c12_stone_stair_hill_assembly", *parts)


PIECE_META = {"colliderMode": "trimesh", "root_extras": {
    "workOrder": "WO-C12-015", "riseMm": 6000,
    "circulation": ["ground_entry", "lower_flight", "mid_arrival",
                    "mid_departure", "upper_flight", "top_beach"]}}


if __name__ == "__main__":
    s3d.export(build(), "delivery/beach-stairs/c12_stone_stair_hill_assembly.glb")
