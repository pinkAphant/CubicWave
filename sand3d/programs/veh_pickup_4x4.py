"""Harlequin Open-Closure 4x4 Utility Pickup (1920 x 4760 x 1760 mm).

True 3-view CSG boolean shell (`YZ ∩ XY ∩ XZ`) with:
- High-clearance 35 deg approach / 33 deg departure bevels, curved bull-nose,
  70 mm box-flared 4x4 wheel-arch blisters over front & rear axles, tucked cab
  waist, rocker under-tuck, bodyside camber, 15 deg tumblehome, raked cab
  backlight, and doubly-crowned cab roof (zero flat square brick sides).
- All 4 closures (`hood`, `door_fl`, `door_fr`, `tailgate`) + curved door glass
  sliced directly from the 3-view manifold, with integral wheelwell tubs and
  anti-slip floor ribs inside the open cargo bed.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sand3d as s3d
from _vehicle_shell import (
    HARLEQUIN_BLUE,
    HARLEQUIN_GREEN,
    HARLEQUIN_ORANGE,
    HARLEQUIN_RED,
    HARLEQUIN_TEAL,
    HARLEQUIN_YELLOW,
    build_vehicle,
)

WHEEL_R = 400
WHEEL_W = 275
AXLE_Y_FRONT = -1520
AXLE_Y_REAR = 1480
TRACK_X = 820

CFG = {
    "id": "veh_pickup_4x4",
    "half_w": 960,
    "waist_half_w": 890,
    "wall_t": 36,
    "y_nose": -2380,
    "y_tail": 2380,
    "z_top": 1760,
    "floor_z": 280,
    "wheel_r": WHEEL_R,
    "wheel_w": WHEEL_W,
    "arch_clearance": 68,
    "axle_y_front": AXLE_Y_FRONT,
    "axle_y_rear": AXLE_Y_REAR,
    "track_x": TRACK_X,
    "engine_y": -1720,
    "engine_z": 380,
    "cabin_y": -230,
    "hood_y0": -2210,
    "z_cantrail_split": 1656,
    "bed_ribs": True,

    # 1. YZ side silhouette: 35 deg offroad approach ramp, sculpted clamshell hood,
    #    raked windshield, crowned cab roof peaking at z=1760, raked 74 deg cab
    #    backlight, tapered cargo bed rail, and 33 deg rear departure bevel.
    "side_yz": [
        (-1960, 280),
        (-2380, 575),
        (-2380, 760),
        (-2280, 995),
        (-2060, 1065),
        (-1120, 1165),
        (-560, 1726),
        (-360, 1752),
        (-150, 1760),
        (80, 1751),
        (260, 1732),
        (430, 1175),
        (1620, 1155),
        (2320, 1120),
        (2380, 1065),
        (2380, 560),
        (1940, 295),
    ],

    # 2. XY planform: curved bull-nose, 70 mm 4x4 box-flared blisters over front &
    #    rear axles (+-960), tucked cab waist (+-890), curved rear bumper corners.
    "plan_xy": [
        (0, -2380),
        (510, -2350),
        (780, -2255),
        (890, -2090),
        (960, -1950),
        (960, -1040),
        (890, -900),
        (890, 350),
        (960, 520),
        (960, 2020),
        (885, 2240),
        (720, 2352),
        (0, 2380),
        (-720, 2352),
        (-885, 2240),
        (-960, 2020),
        (-960, 520),
        (-890, 350),
        (-890, -900),
        (-960, -1040),
        (-960, -1950),
        (-890, -2090),
        (-780, -2255),
        (-510, -2350),
    ],

    # 3. XZ cross-section: high-clearance rocker under-tuck, cambered fender crest
    #    (+-960), beltline shoulder, 15 deg tumblehome, 5-pt crowned cab roof arch.
    "cross_xz": [
        (-810, 280),
        (810, 280),
        (915, 480),
        (960, 680),
        (960, 920),
        (900, 1150),
        (730, 1716),
        (400, 1749),
        (0, 1760),
        (-400, 1749),
        (-730, 1716),
        (-900, 1150),
        (-960, 920),
        (-960, 680),
        (-915, 480),
    ],

    # Raked window apertures + open cargo bed cut (above z=680 so bumper at y=2380 stays intact)
    "windshield": {"y0": -1065, "z0": 1205, "y1": -600, "z1": 1688, "w": 1240},
    "side_window_yz": [
        (-915, 1172),
        (195, 1172),
        (195, 1608),
        (-525, 1608),
    ],
    "rear_window": {"y0": 285, "z0": 1665, "y1": 405, "z1": 1245, "w": 1120},
    "bed_cut": {"w": 1160, "d": 1830, "h": 620, "y": 1385, "z": 680},

    # CSG closure volumes carved directly from `shell` (sloped to clear wheelwells cleanly)
    "hood_cut": {
        "w": 1180,
        "yz": [(-2200, 975), (-1135, 1095), (-1135, 1220), (-2200, 1095)],
        "vent_w": 460,
        "vent_d": 290,
        "vent_y": -1660,
        "vent_z": 1112,
        "vent_rx": 5.5,
        "pivot": (0, -1135, 1146),
    },
    "door_cut": {
        "y_hinge": -980,
        "y_latch": 240,
        "z_sill": 355,
        "z_belt": 1155,
        "yz": [
            (-980, 355),
            (240, 355),
            (240, 1648),
            (-545, 1648),
            (-980, 1155),
        ],
    },
    "rear_closure": {
        "name": "tailgate",
        "w": 1164,
        "w_panel": 1152,
        "yz": [
            (2285, 682),
            (2410, 682),
            (2410, 1150),
            (2285, 1150),
        ],
        "has_glass": False,
        "pivot": (0, 2345, 695),
        "axis": "-X",
        "range": (0, 90),
    },
    "lighting": {
        "grille_w": 720,
        "grille_h": 140,
        "nose_y": -2355,
        "nose_z": 760,
        "hl_x": 550,
        "tl_x": 740,
        "tail_y": 2340,
        "tail_z": 780,
    },
    "colors": {
        "body": HARLEQUIN_TEAL,
        "fender_fl": HARLEQUIN_ORANGE,
        "fender_fr": HARLEQUIN_GREEN,
        "quarter_rl": HARLEQUIN_RED,
        "quarter_rr": HARLEQUIN_YELLOW,
        "roof_cage": HARLEQUIN_BLUE,
        "hood": HARLEQUIN_YELLOW,
        "door_fl": HARLEQUIN_RED,
        "door_fr": HARLEQUIN_BLUE,
        "tailgate": HARLEQUIN_GREEN,
    },
}

_SLIP_LNG = {
    "points": [
        {"x": 0.0, "y": 0.0},
        {"x": 0.10, "y": 1.02},
        {"x": 0.22, "y": 1.12},
        {"x": 0.55, "y": 0.94},
        {"x": 1.0, "y": 0.84},
    ],
    "samples": 32,
}
_SLIP_LAT = {
    "points": [
        {"x": 0.0, "y": 0.0},
        {"x": 0.12, "y": 0.96},
        {"x": 0.26, "y": 1.06},
        {"x": 0.65, "y": 0.88},
        {"x": 1.0, "y": 0.78},
    ],
    "samples": 32,
}


def _wheel_tag(steer: bool, weight: float):
    return {
        "ecctrlWheel": {
            "radius": WHEEL_R / 1000.0,
            "width": WHEEL_W / 1000.0,
            "travel": 0.30,
            "sag": 0.08,
            "steer": steer,
            "drive": True,
            "brake": True,
            "driveTorqueWeight": weight,
            "tireGripFactor": 1.10,
            "maxBrakeTorque": 3200.0,
            "lngSlipRatioCurveData": _SLIP_LNG,
            "latSlipRatioCurveData": _SLIP_LAT,
        }
    }


PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "colliderMode": "box",
    "no_collider": ["wheel_fl", "wheel_fr", "wheel_rl", "wheel_rr"],
    "mass_kg": {
        "body": 1480.0,
        "hood": 24.0,
        "door_fl": 32.0,
        "door_fr": 32.0,
        "tailgate": 28.0,
    },
    "node_extras": {
        "wheel_fl": _wheel_tag(True, 0.24),
        "wheel_fr": _wheel_tag(True, 0.24),
        "wheel_rl": _wheel_tag(False, 0.26),
        "wheel_rr": _wheel_tag(False, 0.26),
    },
    "scene_extras": {
        "ikSockets": {
            "driver_seat": [0.32, 0.44, 0.15],
            "passenger_seat": [-0.32, 0.44, 0.15],
            "steering_wheel": [0.32, 0.75, 0.36],
        },
        "tune": {
            "engineHorsepower": 385.0,
            "engineMaxRPM": 6200.0,
            "gearRatios": [3.85, 2.34, 1.56, 1.14, 0.88, 0.72],
            "finalDriveRatio": 4.30,
            "steerRate": 2.4,
            "maxSteerAngle": 0.52,
            "engineTorqueCurveData": {
                "points": [
                    {"x": 0.0, "y": 0.45},
                    {"x": 0.25, "y": 0.82},
                    {"x": 0.55, "y": 1.0},
                    {"x": 0.85, "y": 0.90},
                    {"x": 1.0, "y": 0.72},
                ],
                "samples": 32,
            },
            "steerAngleCurveData": {
                "points": [
                    {"x": 0.0, "y": 1.0},
                    {"x": 0.4, "y": 0.68},
                    {"x": 0.8, "y": 0.38},
                    {"x": 1.0, "y": 0.26},
                ],
                "samples": 32,
            },
        },
    },
}


def build():
    return build_vehicle(CFG)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_pickup_4x4.glb")
