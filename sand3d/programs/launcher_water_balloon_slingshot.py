"""launcher_water_balloon_slingshot — 280 x 540 x 360 Co-op Wrist-Braced Water-Balloon Y-Slingshot Cannon.

Heavy laminated birch & hazard-orange tubular Y-yoke frame (280 mm wide fork tips at z = 360 mm)
with padded forearm wrist-brace stabilizer bar (Y = 540 mm total length, resting on z = 0),
twin surgical-latex yellow elastic bands, and a leather launch pouch cradling a glossy
cyan/magenta water balloon (pouch_pull, 0.3 kg, kind="prismatic", axis="Y", range=(0, 180)).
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

W, L, H = 280, 540, 360
HAZARD_ORANGE = ("painted_metal", "#f97316")
BIRCH_LAM = ("birch", "#d4a359")
FOAM_BLACK = ("rubber", "#1e232a")
LATEX_YELLOW = ("rubber", "#eab308")
LEATHER_POUCH = ("leather", "#7c3f1d")
BALLOON_CYAN = ("glossy_plastic", "#06b6d4")
BALLOON_MAGENTA = ("glossy_plastic", "#ec4899")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 1.6, "pouch_pull": 0.3},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "launcher_water_balloon_slingshot",
        "socketType": "hand_grip",
        "IK_Palm_Primary": [0.0, 0.10, -0.05],
        "IK_Index_Trigger": [0.0, 0.12, -0.02],
        "IK_Palm_Forend": [0.0, 0.22, -0.16],
        "Socket_Muzzle": [0.0, 0.28, 0.22],
        "Socket_Eject": [0.0, 0.28, 0.04],
        "launcherSpec": {
            "id": "launcher_water_balloon_slingshot",
            "ammoId": "orb",
            "projectile": "water_balloon",
            "fireRateHz": 1.5,
            "magazineCapacity": 6,
            "reloadSec": 1.2,
            "recoilImpulseNs": 4.5,
            "sockets": {
                "grip_primary": [0.0, 0.10, -0.05],
                "grip_secondary": [0.0, 0.22, -0.16],
                "muzzle": [0.0, 0.28, 0.22],
                "eject_port": [0.0, 0.28, 0.04],
                "sight_align": [0.0, 0.34, 0.0],
            },
        },
    },
}


def build():
    # Hazard-orange tubular Y-yoke frame & wrist-brace stabilizer bar
    # X spans [-140, +140] = 280 mm at the fork tips; Y spans [-270, +270] = 540 mm; Z spans [0, 360] mm
    yoke_hub = s3d.chamfer(s3d.at(s3d.box("body", 96, 86, 62), y=90, z=148), 10)
    arm_l_low = s3d.chamfer(s3d.at(s3d.box("fork_arm_l1", 48, 56, 110), x=-68, y=130, z=186), 8)
    arm_r_low = s3d.chamfer(s3d.at(s3d.box("fork_arm_r1", 48, 56, 110), x=68, y=130, z=186), 8)
    arm_l_top = s3d.chamfer(s3d.at(s3d.box("fork_arm_l2", 52, 64, 100), x=-114, y=210, z=260), 10)
    arm_r_top = s3d.chamfer(s3d.at(s3d.box("fork_arm_r2", 52, 64, 100), x=114, y=210, z=260), 10)
    # Forward aiming counterweight stabilizer reaching Y = +270 mm
    front_rod = s3d.chamfer(s3d.at(s3d.box("front_stabilizer", 36, 160, 36), y=190, z=156), 6)
    # Swept wrist-brace side rails running back to Y = -270 mm and touching z = 0
    brace_l = s3d.chamfer(s3d.at(s3d.box("wrist_rail_l", 28, 360, 32), x=-64, y=-90, z=0), 6)
    brace_r = s3d.chamfer(s3d.at(s3d.box("wrist_rail_r", 28, 360, 32), x=64, y=-90, z=0), 6)
    brace_riser_l = s3d.at(s3d.box("brace_riser_l", 28, 44, 130), x=-64, y=68, z=24)
    brace_riser_r = s3d.at(s3d.box("brace_riser_r", 28, 44, 130), x=64, y=68, z=24)
    body = s3d.join(yoke_hub, arm_l_low, arm_r_low, arm_l_top, arm_r_top,
                    front_rod, brace_l, brace_r, brace_riser_l, brace_riser_r)
    s3d.material(body, *HAZARD_ORANGE)

    # Heavy laminated birch ergonomic finger-grooved handle core + fork yoke cheek plates
    grip_core = s3d.chamfer(s3d.at(s3d.box("birch_handle", 62, 74, 160), y=90, z=0), 12)
    cheek_l = s3d.chamfer(s3d.at(s3d.box("birch_cheek_l", 64, 72, 74), x=-86, y=170, z=230), 8)
    cheek_r = s3d.chamfer(s3d.at(s3d.box("birch_cheek_r", 64, 72, 74), x=86, y=170, z=230), 8)
    birch_frame = s3d.join(grip_core, cheek_l, cheek_r)
    s3d.material(birch_frame, *BIRCH_LAM)

    # Padded black foam forearm wrist-brace cuff at rear (reaching Y = -270 mm) + fork tip bumpers
    cuff_strap = s3d.chamfer(s3d.at(s3d.box("wrist_cuff", 168, 76, 56), y=-232, z=0), 12)
    cuff_arch = s3d.chamfer(s3d.at(s3d.box("wrist_arch", 156, 68, 42), y=-232, z=56), 10)
    front_bumper = s3d.chamfer(s3d.at(s3d.box("front_bumper", 56, 36, 56), y=252, z=146), 8)
    foam_pads = s3d.join(cuff_strap, cuff_arch, front_bumper)
    s3d.material(foam_pads, *FOAM_BLACK)

    # Twin surgical-latex yellow elastic tubes anchored at the fork tips
    tube_l = s3d.at(s3d.box("latex_band_l", 26, 220, 26), x=-102, y=110, z=292)
    tube_r = s3d.at(s3d.box("latex_band_r", 26, 220, 26), x=102, y=110, z=292)
    tie_l = s3d.at(s3d.box("latex_tie_l", 64, 48, 36), x=-108, y=210, z=310)
    tie_r = s3d.at(s3d.box("latex_tie_r", 64, 48, 36), x=108, y=210, z=310)
    latex_bands = s3d.join(tube_l, tube_r, tie_l, tie_r)
    s3d.material(latex_bands, *LATEX_YELLOW)

    # Moving leather launch pouch cradling a glossy cyan/magenta water balloon
    # (pouch_pull, 0.3 kg, kind="prismatic", axis="Y", range=(0, 180))
    pouch_cup = s3d.chamfer(s3d.at(s3d.box("leather_pouch", 128, 88, 76), y=-30, z=256), 14)
    pull_tab = s3d.chamfer(s3d.at(s3d.box("pouch_pull_tab", 48, 56, 36), y=-92, z=276), 6)
    strap_l = s3d.at(s3d.box("pouch_strap_l", 28, 76, 28), x=-76, y=16, z=286)
    strap_r = s3d.at(s3d.box("pouch_strap_r", 28, 76, 28), x=76, y=16, z=286)
    pouch_leather = s3d.join(pouch_cup, pull_tab, strap_l, strap_r)
    s3d.material(pouch_leather, *LEATHER_POUCH)

    balloon_main = s3d.chamfer(s3d.at(s3d.box("balloon_cyan", 88, 96, 86), y=-20, z=272), 24)
    s3d.material(balloon_main, *BALLOON_CYAN)

    balloon_knot = s3d.chamfer(s3d.at(s3d.box("balloon_magenta", 56, 44, 34), y=-16, z=326), 8)
    s3d.material(balloon_knot, *BALLOON_MAGENTA)

    pouch_group = s3d.group("pouch_assembly", pouch_leather, balloon_main, balloon_knot)
    s3d.joint("pouch_pull", pouch_group, on=s3d.bbox(body, "-Y"),
              kind="prismatic", axis="Y", range=(0, 180))

    return s3d.assembly("launcher_water_balloon_slingshot",
                        body, birch_frame, foam_pads, latex_bands, pouch_group)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/launcher_water_balloon_slingshot.glb")
