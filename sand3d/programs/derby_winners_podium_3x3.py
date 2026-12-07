"""derby_winners_podium_3x3 — 3000 x 1500 x 1200 Downhill Derby 1st / 2nd / 3rd Place Dance Podium.

Spans one 3000 mm C12 edge (3000 x 1500 x 1200 mm):
- Base checkered stage deck (3000 x 1500 x 150 mm)
- 1st Place Center Pedestal (x in [-500, +500], dance deck at z = 850 mm) with raised
  gold '1' plaque on the -Y front face and a rear trophy plinth holding a spinning
  Golden Soapbox Piston Cup Trophy (`trophy_spin`, revolute Z, 0..90 deg, top at z = 1200 mm)!
- 2nd Place Left Pedestal (x in [-1500, -500], dance deck at z = 620 mm) with silver '2' relief!
- 3rd Place Right Pedestal (x in [+500, +1500], dance deck at z = 440 mm) with bronze '3' relief!
- Carries exact SI-meter character dance `contactDots` for 1st, 2nd, and 3rd place winners!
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

W, D, H = 3000, 1500, 1200
STAGE = ("painted_metal", "#1d232b")
CHALK = ("painted_metal", "#f0efe8")
CRIMSON = ("painted_metal", "#b81d24")
GOLD = ("brass", "#f2b705")
SILVER = ("chrome", "#c8d0d8")
BRONZE = ("copper", "#c87533")

PIECE_META = {
    "colliderMode": "box",
    "mass_kg": {"trophy_spin": 4.5},
    "no_collider": ["plaque_1", "plaque_2", "plaque_3", "trim_gold", "trim_silver", "trim_bronze"],
    "roles": {
        "stage_base": "podium_base",
        "step_1st": "podium_1st",
        "step_2nd": "podium_2nd",
        "step_3rd": "podium_3rd",
        "trophy_spin": "podium_trophy",
        "plaque_1": "trim",
        "plaque_2": "trim",
        "plaque_3": "trim",
        "trim_gold": "trim",
        "trim_silver": "trim",
        "trim_bronze": "trim",
    },
    "root_node": "stage_base",
    "root_extras": {
        "propRole": "derby_winners_podium",
        "socketType": "floor",
        "danceAnimations": ["dance_01", "dance_02", "dance_03", "dance_04", "dance_05", "dance_06"],
        "contactDots": [
            {"role": "podium_1st_center", "pos": [0.0, 0.85, 0.05]},
            {"role": "podium_1st_foot_l", "pos": [-0.14, 0.85, 0.05]},
            {"role": "podium_1st_foot_r", "pos": [0.14, 0.85, 0.05]},
            {"role": "podium_2nd_center", "pos": [-1.00, 0.62, 0.05]},
            {"role": "podium_2nd_foot_l", "pos": [-1.14, 0.62, 0.05]},
            {"role": "podium_2nd_foot_r", "pos": [-0.86, 0.62, 0.05]},
            {"role": "podium_3rd_center", "pos": [1.00, 0.44, 0.05]},
            {"role": "podium_3rd_foot_l", "pos": [0.86, 0.44, 0.05]},
            {"role": "podium_3rd_foot_r", "pos": [1.14, 0.44, 0.05]},
        ],
    },
}


def build():
    # Base stage platform (3000 x 1500 x 150 mm)
    base = s3d.material(s3d.chamfer(s3d.box("stage_base", W, D, 150), 16), *STAGE)

    # Top trim caps sitting 48 mm ABOVE the white pedestals (zero coplanar z-fighting!)
    # step_1st z=150..802, trim_gold z=802..850 (top at 850)
    # step_2nd z=150..576, trim_silver z=576..620 (top at 620)
    # step_3rd z=150..396, trim_bronze z=396..440 (top at 440)
    step_1 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("step_1st", 1000, 1360, 652), x=0, y=0, z=150), 14),
        *CHALK)
    step_2 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("step_2nd", 960, 1360, 426), x=-980, y=0, z=150), 14),
        *CHALK)
    step_3 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("step_3rd", 960, 1360, 246), x=980, y=0, z=150), 14),
        *CHALK)

    trim_1 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("trim_gold", 1016, 1380, 48), x=0, y=0, z=802), 8),
        *GOLD)
    trim_2 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("trim_silver", 976, 1380, 44), x=-980, y=0, z=576), 8),
        *SILVER)
    trim_3 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("trim_bronze", 976, 1380, 44), x=980, y=0, z=396), 8),
        *BRONZE)

    # Proud 3D block number '1' on center front (-Y)
    p1_back = s3d.at(s3d.box("plaque_1", 340, 24, 380), x=0, y=-688, z=310)
    p1_bar = s3d.at(s3d.box("num_1_stem", 84, 44, 280), x=0, y=-698, z=360)
    p1_foot = s3d.at(s3d.box("num_1_foot", 180, 44, 52), x=0, y=-698, z=360)
    p1_top = s3d.at(s3d.box("num_1_beak", 130, 44, 52), x=-24, y=-698, z=588)
    plaque_1 = s3d.material(s3d.join(p1_back, p1_bar, p1_foot, p1_top), *GOLD)

    # Proud 3D block number '2' on left front (-Y)
    p2_back = s3d.at(s3d.box("plaque_2", 300, 24, 280), x=-980, y=-688, z=240)
    p2_t = s3d.at(s3d.box("n2_t", 170, 44, 42), x=-980, y=-698, z=438)
    p2_m = s3d.at(s3d.box("n2_m", 170, 44, 42), x=-980, y=-698, z=358)
    p2_b = s3d.at(s3d.box("n2_b", 170, 44, 42), x=-980, y=-698, z=278)
    p2_r = s3d.at(s3d.box("n2_r", 44, 44, 122), x=-917, y=-698, z=358)
    p2_l = s3d.at(s3d.box("n2_l", 44, 44, 122), x=-1043, y=-698, z=278)
    plaque_2 = s3d.material(s3d.join(p2_back, p2_t, p2_m, p2_b, p2_r, p2_l), *SILVER)

    # Proud 3D block number '3' on right front (-Y)
    p3_back = s3d.at(s3d.box("plaque_3", 280, 24, 200), x=980, y=-688, z=185)
    p3_t = s3d.at(s3d.box("n3_t", 150, 44, 34), x=980, y=-698, z=325)
    p3_m = s3d.at(s3d.box("n3_m", 130, 44, 34), x=990, y=-698, z=268)
    p3_b = s3d.at(s3d.box("n3_b", 150, 44, 34), x=980, y=-698, z=210)
    p3_r = s3d.at(s3d.box("n3_r", 42, 44, 149), x=1034, y=-698, z=210)
    plaque_3 = s3d.material(s3d.join(p3_back, p3_t, p3_m, p3_b, p3_r), *BRONZE)

    # Spinning Championship Soapbox Piston-Cup Trophy on rear of 1st place step (z = 850..1200)
    t_ped = s3d.at(s3d.box("t_ped", 220, 220, 90), x=0, y=460, z=850)
    t_stem = s3d.at(s3d.extrude("t_stem", s3d.polygon(12, 90), 110), x=0, y=460, z=940)
    t_cup = s3d.at(s3d.extrude("t_cup", s3d.polygon(12, 260), 150), x=0, y=460, z=1050)
    trophy_body = s3d.material(s3d.join(t_ped, t_stem, t_cup), *GOLD)
    trophy = s3d.group("trophy_group", trophy_body)
    s3d.joint("trophy_spin", trophy, on=s3d.bbox(step_1, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("derby_winners_podium_3x3", base, step_1, step_2, step_3,
                        trim_1, trim_2, trim_3, plaque_1, plaque_2, plaque_3, trophy)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/derby_winners_podium_3x3.glb")
