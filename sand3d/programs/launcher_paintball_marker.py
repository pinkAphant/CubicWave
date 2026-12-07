"""launcher_paintball_marker — 140 x 680 x 380 90s Tippmann / Dreamcast Semi-Auto CO2 Paintball Marker.

Anodized cobalt-blue & slate-black receiver (body, 2.4 kg), ported aluminum barrel along Y
(680 mm total length), angled bottom black CO2 cylinder tank resting at z = 0, offset top
translucent smoke-black gravity-fed 200-round paintball hopper (z up to 380 mm, X = 140 mm
total width) filled with visible neon lime/pink/cyan paintball spheres inside (no_collider on
inner paintballs), and a reciprocating top cocking bolt handle (bolt_slide, 0.3 kg,
kind="prismatic", axis="Y", range=(0, 65)).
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

W, L, H = 140, 680, 380
COBALT_ANO = ("painted_metal", "#1e40af")
SLATE_BLACK = ("rubber", "#1e242b")
ALUM_PORTED = ("aluminium", "#9aa5b1")
BRASS_VALVE = ("brass", "#d4af37")
HOPPER_SMOKE = ("glass", "#22272e")
PB_LIME = ("glossy_plastic", "#84cc16")
PB_PINK = ("glossy_plastic", "#ec4899")
PB_CYAN = ("glossy_plastic", "#06b6d4")
CHROME_BOLT = ("chrome", "#d8dee6")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 2.4, "bolt_slide": 0.3},
    "colliderMode": "box",
    "no_collider": ["paintballs_lime", "paintballs_pink", "paintballs_cyan"],
    "root_extras": {
        "propRole": "launcher_paintball_marker",
        "socketType": "hand_grip",
        "IK_Palm_Primary": [0.0, 0.11, -0.06],
        "IK_Index_Trigger": [0.0, 0.13, -0.02],
        "IK_Palm_Forend": [0.0, 0.14, 0.18],
        "Socket_Muzzle": [0.0, 0.20, 0.34],
        "Socket_Eject": [0.04, 0.22, 0.02],
        "launcherSpec": {
            "id": "launcher_paintball_marker",
            "ammoId": "orb",
            "projectile": "paintball_splat",
            "fireRateHz": 8.5,
            "magazineCapacity": 40,
            "reloadSec": 1.6,
            "recoilImpulseNs": 2.2,
            "sockets": {
                "grip_primary": [0.0, 0.11, -0.06],
                "grip_secondary": [0.0, 0.14, 0.18],
                "muzzle": [0.0, 0.20, 0.34],
                "eject_port": [0.04, 0.22, 0.02],
                "sight_align": [0.0, 0.32, -0.04],
            },
        },
    },
}


def build():
    # Anodized cobalt-blue die-cast receiver body (X centered, Y in [-180, +130])
    recv_upper = s3d.chamfer(s3d.at(s3d.box("body", 58, 310, 74), y=-25, z=164), 8)
    recv_lower = s3d.chamfer(s3d.at(s3d.box("recv_lower", 50, 210, 48), y=-35, z=122), 6)
    feed_elbow = s3d.chamfer(s3d.at(s3d.box("feed_elbow", 56, 62, 68), x=28, y=10, z=224), 8)
    asa_block = s3d.chamfer(s3d.at(s3d.box("asa_adapter", 48, 76, 44), y=-105, z=36), 6)
    body = s3d.join(recv_upper, recv_lower, feed_elbow, asa_block)
    s3d.material(body, *COBALT_ANO)

    # Slate-black pistol grip, foregrip, and bottom CO2 cylinder tank resting at z = 0
    # Total Y spans [-340, +340] = 680 mm: CO2 tank rear reaches Y = -340 mm, barrel tip reaches Y = +340 mm
    grip_main = s3d.chamfer(s3d.at(s3d.box("pistol_grip", 44, 62, 114), y=-75, z=44), 8)
    t_guard = s3d.at(s3d.box("trigger_guard", 28, 72, 54), y=-22, z=78)
    fore_grip = s3d.chamfer(s3d.at(s3d.box("fore_grip", 46, 58, 108), y=110, z=68), 8)
    co2_tank = s3d.chamfer(s3d.at(s3d.box("co2_tank", 88, 220, 88), y=-230, z=0), 18)
    co2_boot = s3d.chamfer(s3d.at(s3d.box("co2_boot", 94, 52, 92), y=-314, z=0), 12)
    black_furniture = s3d.join(grip_main, t_guard, fore_grip, co2_tank, co2_boot)
    s3d.material(black_furniture, *SLATE_BLACK)

    # Ported aluminum barrel extending along +Y to Y = +340 mm + braided steel gas line
    shroud = s3d.at(s3d.extrude("barrel_shroud", s3d.polygon(12, 46), 110),
                    rx=-90, y=130, z=200)
    barrel_tube = s3d.at(s3d.extrude("ported_barrel", s3d.polygon(12, 32), 210),
                         rx=-90, y=130, z=200)
    muzzle_tip = s3d.at(s3d.extrude("muzzle_tip", s3d.polygon(12, 38), 36),
                        rx=-90, y=304, z=200)
    gas_hose = s3d.at(s3d.box("braided_hose", 20, 180, 20), y=-10, z=54)
    double_trig = s3d.at(s3d.box("double_trigger", 16, 22, 42), y=-16, z=86)
    alum_parts = s3d.join(shroud, barrel_tube, muzzle_tip, gas_hose, double_trig)
    s3d.material(alum_parts, *ALUM_PORTED)

    # Brass CO2 tank pin valve & burst disc
    valve_neck = s3d.at(s3d.box("co2_valve", 42, 44, 42), y=-124, z=26)
    s3d.material(valve_neck, *BRASS_VALVE)

    # Offset top translucent smoke-black 200-round gravity-fed paintball hopper
    # Spans X in [-70, +70] = 140 mm total width, top lid reaching exact Z = 380 mm
    hopper_neck = s3d.at(s3d.box("hopper_neck", 48, 52, 40), x=32, y=10, z=266)
    hopper_shell = s3d.chamfer(s3d.at(s3d.box("hopper_shell", 124, 210, 86), x=8, y=-10, z=286), 18)
    hopper_lid = s3d.chamfer(s3d.at(s3d.box("hopper_lid", 88, 96, 16), x=8, y=-20, z=364), 4)
    # Left (-X) sling plate at x = -70 and right (+X) hopper bulge at x = +70 -> exact X = 140 mm
    left_mount = s3d.at(s3d.box("left_sling_loop", 24, 52, 44), x=-58, y=-70, z=178)
    hopper = s3d.join(hopper_neck, hopper_shell, hopper_lid, left_mount)
    s3d.material(hopper, *HOPPER_SMOKE)

    # Visible neon lime / pink / cyan paintball spheres inside hopper (no_collider)
    pb_l1 = s3d.chamfer(s3d.at(s3d.box("paintballs_lime", 28, 28, 28), x=-12, y=-52, z=304), 8)
    pb_l2 = s3d.chamfer(s3d.at(s3d.box("pb_l2", 28, 28, 28), x=28, y=24, z=316), 8)
    pb_lime = s3d.join(pb_l1, pb_l2)
    s3d.material(pb_lime, *PB_LIME)

    pb_p1 = s3d.chamfer(s3d.at(s3d.box("paintballs_pink", 28, 28, 28), x=22, y=-24, z=308), 8)
    pb_p2 = s3d.chamfer(s3d.at(s3d.box("pb_p2", 28, 28, 28), x=-16, y=18, z=322), 8)
    pb_pink = s3d.join(pb_p1, pb_p2)
    s3d.material(pb_pink, *PB_PINK)

    pb_c1 = s3d.chamfer(s3d.at(s3d.box("paintballs_cyan", 28, 28, 28), x=4, y=-70, z=324), 8)
    pb_c2 = s3d.chamfer(s3d.at(s3d.box("pb_c2", 28, 28, 28), x=6, y=46, z=306), 8)
    pb_cyan = s3d.join(pb_c1, pb_c2)
    s3d.material(pb_cyan, *PB_CYAN)

    # Reciprocating top/side cocking bolt handle (bolt_slide, 0.3 kg, prismatic Y, range=(0, 65))
    bolt_body = s3d.chamfer(s3d.at(s3d.box("bolt_carrier", 34, 110, 32), y=-95, z=214), 6)
    bolt_knob = s3d.chamfer(s3d.at(s3d.box("cocking_knob", 56, 32, 32), x=-34, y=-110, z=214), 6)
    bolt = s3d.join(bolt_body, bolt_knob)
    s3d.material(bolt, *CHROME_BOLT)
    s3d.joint("bolt_slide", bolt, on=s3d.bbox(body, "-Y"),
              kind="prismatic", axis="Y", range=(0, 65))

    return s3d.assembly("launcher_paintball_marker",
                        body, black_furniture, alum_parts, valve_neck,
                        hopper, pb_lime, pb_pink, pb_cyan, bolt)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/launcher_paintball_marker.glb")
