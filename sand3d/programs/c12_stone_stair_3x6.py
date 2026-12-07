"""Exact 3000 x 6000 mm stone stair: 20 x 150 mm risers, 300 mm going."""
import sand3d as s3d

WIDTH_MM = 3000
RUN_MM = 6000
RISE_MM = 3000
RISER_MM = 150
GOING_MM = 300
TREAD_COUNT = 20
STONE = ("concrete", "#A79F91")
BOTTOM_SOCKET = {"kind": "edge", "position_mm": (0, -3000, 0), "yaw": 0}
TOP_SOCKET = {"kind": "edge", "position_mm": (0, 3000, 3000), "yaw": 6}

PIECE_META = {
    "roles": {f"tread_{i:02d}": "stair_tread" for i in range(1, 21)},
    "root_extras": {"workOrder": "WO-C12-015", "treadCount": 20,
                    "riserMm": 150, "goingMm": 300,
                    "bottomSocket": BOTTOM_SOCKET, "topSocket": TOP_SOCKET},
}


def tread_table():
    return [
        {"index": i, "width_mm": WIDTH_MM, "going_mm": GOING_MM,
         "riser_mm": RISER_MM, "y0_mm": -3000 + (i - 1) * GOING_MM,
         "y1_mm": -3000 + i * GOING_MM, "top_mm": i * RISER_MM}
        for i in range(1, TREAD_COUNT + 1)
    ]


def build():
    parts = []
    for row in tread_table():
        tread = s3d.at(
            s3d.box(f"tread_{row['index']:02d}", WIDTH_MM, GOING_MM, row["top_mm"]),
            y=(row["y0_mm"] + row["y1_mm"]) / 2)
        s3d.material(tread, *STONE)
        parts.append(tread)
    return s3d.assembly("c12_stone_stair_3x6", *parts)


if __name__ == "__main__":
    s3d.export(build(), "delivery/beach-stairs/c12_stone_stair_3x6.glb")
