"""Harlequin Group B AWD Rally Coupe (1840 x 4160 x 1360 mm).

True 3-view CSG boolean shell (`YZ ∩ XY ∩ XZ`) with:
- Parabolic nose/tail taper, 70 mm Quattro widebody box-flared fender blisters,
  rocker under-tuck, bodyside camber, 17 deg tumblehome, and doubly-crowned roof.
- All 4 closures (`hood`, `door_fl`, `door_fr`, `trunk`) + curved glass panes
  boolean-sliced directly from the 3-view manifold for 0.000 mm shutlines.
- 4 detached 12-segment 3D wheels with ecctrlWheel + Pacejka/engine tune.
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

WHEEL_R = 320
WHEEL_W = 235
AXLE_Y_FRONT = -1260
AXLE_Y_REAR = 1240
TRACK_X = 785

CFG = {
    "id": "veh_coupe_group_b",
    "half_w": 920,
    "waist_half_w": 850,
    "wall_t": 34,
    "y_nose": -2080,
    "y_tail": 2080,
    "z_top": 1360,
    "floor_z": 185,
    "wheel_r": WHEEL_R,
    "wheel_w": WHEEL_W,
    "arch_clearance": 52,
    "axle_y_front": AXLE_Y_FRONT,
    "axle_y_rear": AXLE_Y_REAR,
    "track_x": TRACK_X,
    "engine_y": -1460,
    "engine_z": 265,
    "cabin_y": 20,
    "hood_y0": -1940,
    "z_cantrail_split": 1256,

    # 1. YZ side silhouette: 34 deg approach bevel, wedge nose, raked windshield,
    #    parabolic crowned roof peaking at z=1360, fastback Kamm tail + 32 deg diffuser.
    "side_yz": [
        (-1720, 185),
        (-2080, 420),
        (-2080, 535),
        (-2010, 665),
        (-1820, 725),
        (-940, 855),
        (-360, 1326),
        (-140, 1351),
        (90, 1360),
        (330, 1351),
        (560, 1330),
        (1580, 995),
        (2020, 885),
        (2080, 835),
        (2080, 470),
        (1680, 200),
    ],

    # 2. XY planform: curved nose, 70 mm widebody box-flared blisters over front &
    #    rear axles (+-920), tucked door waist (+-850), tapered Kamm tail.
    "plan_xy": [
        (0, -2080),
        (460, -2055),
        (735, -1975),
        (850, -1830),
        (920, -1690),
        (920, -850),
        (850, -710),
        (850, 560),
        (920, 730),
        (920, 1730),
        (840, 1935),
        (670, 2055),
        (0, 2080),
        (-670, 2055),
        (-840, 1935),
        (-920, 1730),
        (-920, 730),
        (-850, 560),
        (-850, -710),
        (-920, -850),
        (-920, -1690),
        (-850, -1830),
        (-735, -1975),
        (-460, -2055),
    ],

    # 3. XZ cross-section: rocker under-tuck, cambered bodyside crest (+-920),
    #    beltline shoulder, 17 deg greenhouse tumblehome, 5-pt crowned roof arch.
    "cross_xz": [
        (-780, 185),
        (780, 185),
        (885, 340),
        (920, 540),
        (920, 720),
        (860, 855),
        (690, 1316),
        (380, 1349),
        (0, 1360),
        (-380, 1349),
        (-690, 1316),
        (-860, 855),
        (-920, 720),
        (-920, 540),
        (-885, 340),
    ],

    # Raked window apertures (zero vertical-box shark-fins)
    "windshield": {"y0": -885, "z0": 895, "y1": -405, "z1": 1288, "w": 1160},
    "side_window_yz": [
        (-745, 872),
        (425, 872),
        (425, 1212),
        (-325, 1212),
    ],
    "quarter_window_yz": [
        (505, 882),
        (920, 955),
        (920, 1145),
        (505, 1212),
    ],
    "rear_window": {"y0": 680, "z0": 1282, "y1": 1540, "z1": 1002, "w": 1060},

    # CSG closure volumes carved directly from `shell` (sloped to clear wheelwells cleanly)
    "hood_cut": {
        "w": 1120,
        "yz": [(-1930, 635), (-955, 785), (-955, 910), (-1930, 745)],
        "vent_w": 420,
        "vent_d": 260,
        "vent_y": -1440,
        "vent_z": 776,
        "vent_rx": 8.0,
        "pivot": (0, -955, 838),
    },
    "door_cut": {
        "y_hinge": -810,
        "y_latch": 465,
        "z_sill": 255,
        "z_belt": 855,
        "yz": [
            (-810, 255),
            (465, 255),
            (465, 1248),
            (-345, 1248),
            (-810, 855),
        ],
    },
    "rear_closure": {
        "name": "trunk",
        "w": 1120,
        "yz": [
            (630, 1235),
            (2015, 825),
            (2015, 960),
            (630, 1365),
        ],
        "has_glass": True,
        "wing": {"w": 1340, "d": 190, "h": 42, "y": 1955, "z": 955, "rx": -8},
        "pivot": (0, 635, 1295),
        "axis": "+X",
        "range": (0, 60),
    },
    "lighting": {
        "grille_w": 560,
        "grille_h": 88,
        "nose_y": -2066,
        "nose_z": 495,
        "hl_x": 510,
        "tl_x": 560,
        "tail_y": 2054,
        "tail_z": 660,
    },
    "colors": {
        "body": HARLEQUIN_BLUE,
        "fender_fl": HARLEQUIN_YELLOW,
        "fender_fr": HARLEQUIN_RED,
        "quarter_rl": HARLEQUIN_GREEN,
        "quarter_rr": HARLEQUIN_ORANGE,
        "roof_cage": HARLEQUIN_TEAL,
        "hood": HARLEQUIN_RED,
        "door_fl": HARLEQUIN_GREEN,
        "door_fr": HARLEQUIN_YELLOW,
        "trunk": HARLEQUIN_ORANGE,
    },
}

_SLIP_LNG = {
    "points": [
        {"x": 0.0, "y": 0.0},
        {"x": 0.08, "y": 1.05},
        {"x": 0.18, "y": 1.15},
        {"x": 0.5, "y": 0.92},
        {"x": 1.0, "y": 0.80},
    ],
    "samples": 32,
}
_SLIP_LAT = {
    "points": [
        {"x": 0.0, "y": 0.0},
        {"x": 0.1, "y": 1.0},
        {"x": 0.22, "y": 1.12},
        {"x": 0.6, "y": 0.90},
        {"x": 1.0, "y": 0.78},
    ],
    "samples": 32,
}


def _wheel_tag(steer: bool, weight: float):
    return {
        "ecctrlWheel": {
            "radius": WHEEL_R / 1000.0,
            "width": WHEEL_W / 1000.0,
            "travel": 0.22,
            "sag": 0.06,
            "steer": steer,
            "drive": True,
            "brake": True,
            "driveTorqueWeight": weight,
            "tireGripFactor": 1.15,
            "maxBrakeTorque": 2400.0,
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
        "body": 980.0,
        "hood": 18.0,
        "door_fl": 26.0,
        "door_fr": 26.0,
        "trunk": 20.0,
    },
    "node_extras": {
        "wheel_fl": _wheel_tag(True, 0.22),
        "wheel_fr": _wheel_tag(True, 0.22),
        "wheel_rl": _wheel_tag(False, 0.28),
        "wheel_rr": _wheel_tag(False, 0.28),
    },
    "scene_extras": {
        "ikSockets": {
            "driver_seat": [0.32, 0.34, -0.10],
            "passenger_seat": [-0.32, 0.34, -0.10],
            "steering_wheel": [0.32, 0.66, 0.11],
        },
        "tune": {
            "engineHorsepower": 420.0,
            "engineMaxRPM": 8200.0,
            "gearRatios": [3.25, 2.18, 1.54, 1.16, 0.92, 0.76],
            "finalDriveRatio": 4.11,
            "steerRate": 2.8,
            "maxSteerAngle": 0.56,
            "engineTorqueCurveData": {
                "points": [
                    {"x": 0.0, "y": 0.45},
                    {"x": 0.35, "y": 0.85},
                    {"x": 0.68, "y": 1.0},
                    {"x": 0.90, "y": 0.92},
                    {"x": 1.0, "y": 0.75},
                ],
                "samples": 24,
            },
            "steerAngleCurveData": {
                "points": [
                    {"x": 0.0, "y": 1.0},
                    {"x": 0.5, "y": 0.55},
                    {"x": 1.0, "y": 0.28},
                ],
                "samples": 16,
            },
        },
    },
}


def build():
    return build_vehicle(CFG)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_coupe_group_b.glb")
