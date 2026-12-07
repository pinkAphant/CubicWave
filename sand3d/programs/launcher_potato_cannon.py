"""launcher_potato_cannon — 180 x 960 x 320 Adult Pine Derby PVC Spud Gun / Potato Cannon.

Schedule-40 white PVC combustion chamber (d = 140 mm rear cylinder, purple PVC primer bands
#7b2cbf at the pipe joints), blue/crimson BBQ piezo spark igniter grip + trigger guard,
12-gon pressure gauge dial on the side (X = 180 mm total width), long 60 mm white PVC barrel
extending along Y (960 mm total Y length), wooden display cradle/bipod feet touching z = 0
(Z = 320 mm total height), and a sliding under-barrel bicycle-pump/forend handle (pump_slide,
0.6 kg, kind="prismatic", axis="Y", range=(0, 140)).
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look

    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values

    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, L, H = 180, 960, 320
PVC_WHITE = ("glossy_plastic", "#f2f4f7")
PRIMER_PURPLE = ("plastic", "#7b2cbf")
PIEZO_BLUE = ("painted_metal", "#1d4ed8")
PIEZO_CRIMSON = ("glossy_plastic", "#dc2626")
WOOD_CRADLE = ("pine", "#c88a48")
BRASS_GAUGE = ("brass", "#d4af37")
GAUGE_FACE = ("ceramic", "#fffdf7")
RUBBER_PUMP = ("rubber", "#1f242a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 3.8, "pump_slide": 0.6},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "launcher_potato_cannon",
        "socketType": "hand_grip",
        "IK_Palm_Primary": [0.0, 0.08, -0.18],
        "IK_Index_Trigger": [0.0, 0.10, -0.14],
        "IK_Palm_Forend": [0.0, 0.12, 0.22],
        "Socket_Muzzle": [0.0, 0.22, 0.48],
        "Socket_Eject": [0.06, 0.22, -0.32],
        "launcherSpec": {
            "id": "launcher_potato_cannon",
            "ammoId": "orb",
            "projectile": "russet_potato",
            "fireRateHz": 0.8,
            "magazineCapacity": 4,
            "reloadSec": 2.2,
            "recoilImpulseNs": 16.0,
            "sockets": {
                "grip_primary": [0.0, 0.08, -0.18],
                "grip_secondary": [0.0, 0.12, 0.22],
                "muzzle": [0.0, 0.22, 0.48],
                "eject_port": [0.06, 0.22, -0.32],
                "sight_align": [0.0, 0.28, -0.10],
            },
        },
    },
}


def build():
    # Schedule-40 white PVC combustion chamber (d=140 mm, Y in [-460, -100], Z center 220 -> Z in [150, 290])
    # plus rear screw cleanout cap (Y in [-480, -450]) and long 60 mm barrel extending to Y = +480 (total Y = 960 mm)
    rear_cap = s3d.chamfer(s3d.at(s3d.box("body", 110, 34, 110), y=-463, z=165), 10)
    chamber = s3d.at(s3d.extrude("pvc_chamber", s3d.polygon(12, 140), 350),
                     rx=-90, y=-450, z=220)
    reducer = s3d.at(s3d.extrude("pvc_reducer", s3d.polygon(12, 108), 70),
                     rx=-90, y=-110, z=220)
    barrel = s3d.at(s3d.extrude("pvc_barrel", s3d.polygon(12, 60), 530),
                    rx=-90, y=-50, z=220)
    muzzle_collar = s3d.at(s3d.extrude("muzzle_collar", s3d.polygon(12, 72), 40),
                           rx=-90, y=440, z=220)
    # Front iron sight fin reaching exact top Z = 320 mm
    front_sight = s3d.at(s3d.box("front_sight", 18, 36, 72), y=430, z=248)
    rear_sight = s3d.at(s3d.box("rear_sight", 38, 28, 34), y=-140, z=286)
    under_rail = s3d.at(s3d.box("pump_guide_rail", 32, 340, 26), y=120, z=168)
    body = s3d.join(rear_cap, chamber, reducer, barrel, muzzle_collar,
                    front_sight, rear_sight, under_rail)
    s3d.material(body, *PVC_WHITE)

    # Sloppy purple PVC primer bands (#7b2cbf) at the pipe joints
    primer_rear = s3d.at(s3d.extrude("primer_rear", s3d.polygon(12, 144), 26),
                         rx=-90, y=-448, z=220)
    primer_mid = s3d.at(s3d.extrude("primer_mid", s3d.polygon(12, 144), 30),
                        rx=-90, y=-124, z=220)
    primer_front = s3d.at(s3d.extrude("primer_front", s3d.polygon(12, 66), 28),
                          rx=-90, y=-46, z=220)
    primer_bands = s3d.join(primer_rear, primer_mid, primer_front)
    s3d.material(primer_bands, *PRIMER_PURPLE)

    # Blue BBQ piezo spark igniter grip + trigger guard
    grip_post = s3d.chamfer(s3d.at(s3d.box("piezo_grip", 44, 68, 136), y=-180, z=30), 8)
    guard_bot = s3d.at(s3d.box("trigger_guard_b", 32, 84, 16), y=-142, z=74)
    guard_front = s3d.at(s3d.box("trigger_guard_f", 32, 16, 68), y=-108, z=74)
    igniter_box = s3d.chamfer(s3d.at(s3d.box("igniter_box", 76, 92, 64), x=-52, y=-260, z=188), 6)
    piezo_grip = s3d.join(grip_post, guard_bot, guard_front, igniter_box)
    s3d.material(piezo_grip, *PIEZO_BLUE)

    # Crimson piezo spark clicker button & trigger blade
    trigger = s3d.at(s3d.box("piezo_trigger", 20, 24, 44), y=-136, z=96)
    spark_btn = s3d.at(s3d.box("spark_btn", 20, 28, 28), x=-80, y=-260, z=206)
    wire_lead = s3d.at(s3d.box("spark_wire", 18, 120, 18), x=-76, y=-330, z=210)
    piezo_red = s3d.join(trigger, spark_btn, wire_lead)
    s3d.material(piezo_red, *PIEZO_CRIMSON)

    # 12-gon brass pressure gauge dial on the +X side (X spanning exactly [-90, +90] = 180 mm)
    # Left side (-X) reaches x = -90 via igniter clamp bracket
    left_bracket = s3d.at(s3d.box("left_clamp", 40, 48, 48), x=-70, y=-260, z=196)
    gauge_stem = s3d.at(s3d.box("gauge_stem", 36, 26, 26), x=58, y=-210, z=220)
    gauge_case = s3d.at(s3d.extrude("gauge_case", s3d.polygon(12, 76), 24),
                        ry=90, x=66, y=-210, z=220)
    brass_hw = s3d.join(left_bracket, gauge_stem, gauge_case)
    s3d.material(brass_hw, *BRASS_GAUGE)

    gauge_dial = s3d.at(s3d.extrude("gauge_dial", s3d.polygon(12, 56), 6),
                        ry=90, x=82, y=-210, z=220)
    s3d.material(gauge_dial, *GAUGE_FACE)

    # Wooden Pine Derby display cradle / bipod feet touching floor z = 0
    foot_rear = s3d.chamfer(s3d.at(s3d.box("cradle_rear", 156, 56, 36), y=-350, z=0), 6)
    riser_rear = s3d.at(s3d.box("riser_rear", 96, 44, 134), y=-350, z=36)
    foot_front = s3d.chamfer(s3d.at(s3d.box("cradle_front", 156, 56, 36), y=80, z=0), 6)
    riser_front = s3d.at(s3d.box("riser_front", 72, 44, 146), y=80, z=36)
    cradle_bar = s3d.at(s3d.box("cradle_bar", 56, 460, 26), y=-135, z=18)
    wood_cradle = s3d.join(foot_rear, riser_rear, foot_front, riser_front, cradle_bar)
    s3d.material(wood_cradle, *WOOD_CRADLE)

    # Sliding under-barrel bicycle-pump / forend handle (pump_slide, prismatic Y, range=(0, 140))
    pump_sleeve = s3d.chamfer(s3d.at(s3d.box("pump_sleeve", 68, 128, 56), y=180, z=120), 8)
    pump_grip = s3d.chamfer(s3d.at(s3d.box("pump_handle", 84, 52, 64), y=180, z=72), 10)
    pump_rod = s3d.at(s3d.box("pump_rod", 22, 160, 22), y=250, z=142)
    pump = s3d.join(pump_sleeve, pump_grip, pump_rod)
    s3d.material(pump, *RUBBER_PUMP)
    s3d.joint("pump_slide", pump, on=s3d.bbox(body, "+Y"),
              kind="prismatic", axis="Y", range=(0, 140))

    return s3d.assembly("launcher_potato_cannon",
                        body, primer_bands, piezo_grip, piezo_red,
                        brass_hw, gauge_dial, wood_cradle, pump)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/launcher_potato_cannon.glb")
