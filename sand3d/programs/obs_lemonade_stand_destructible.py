"""obs_lemonade_stand_destructible — 1800 x 900 x 1950 Suburbia Kids' 25-Cent Cardboard & Crate Lemonade Stand.

Little Rascals / Crazy Taxi roadside hazard! Twin upended wooden apple crates supporting
a plank counter (1800 x 900 mm), translucent yellow glass lemonade pitcher + stack of
red/cyan plastic cups on top, twin vertical timber posts rising to z = 1950 mm, and a
hanging hand-painted yellow overhead banner board ("LEMONADE 25c", sign_swing, 4.0 kg,
revolute X, range=(0, 65)) that swings wildly when smashed through.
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

W, D, H = 1800, 900, 1950
CRATE_PINE = ("pine", "#c89654")
COUNTER_OAK = ("oak", "#9b6b36")
CARDBOARD_TAN = ("oak", "#d6ad72")
SIGN_YELLOW = ("painted_metal", "#f2b705")
LETTER_RED = ("painted_metal", "#c92a2a")
CUP_CYAN = ("plastic", "#00a8e8")
LEMON_GLASS = ("glass", "#ffe066")
STEEL_HOOK = ("brushed_steel", "#8a949e")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 42.0, "sign_swing": 4.0},
    "colliderMode": "box",
    "root_extras": {
        "obstacleRole": "obs_lemonade_stand_destructible",
        "tripImpulseNs": 190.0,
        "crashEffect": "shatter_lemonade_splash",
    },
}


def build():
    # Twin upended wooden apple crates at z = 0..760 mm + plank counter spanning full 1800 x 900 mm
    # Left apple crate: X in [-820, -320], Y in [-380, +380], Z in [0, 760]
    crate_l_front = s3d.at(s3d.box("body", 500, 48, 760), x=-570, y=-356, z=0)
    crate_l_back = s3d.at(s3d.box("crate_l_back", 500, 48, 760), x=-570, y=356, z=0)
    crate_l_side1 = s3d.at(s3d.box("crate_l_s1", 48, 664, 760), x=-796, y=0, z=0)
    crate_l_side2 = s3d.at(s3d.box("crate_l_s2", 48, 664, 760), x=-344, y=0, z=0)

    # Right apple crate: X in [+320, +820], Y in [-380, +380], Z in [0, 760]
    crate_r_front = s3d.at(s3d.box("crate_r_front", 500, 48, 760), x=570, y=-356, z=0)
    crate_r_back = s3d.at(s3d.box("crate_r_back", 500, 48, 760), x=570, y=356, z=0)
    crate_r_side1 = s3d.at(s3d.box("crate_r_s1", 48, 664, 760), x=796, y=0, z=0)
    crate_r_side2 = s3d.at(s3d.box("crate_r_s2", 48, 664, 760), x=344, y=0, z=0)

    # Twin vertical timber posts rising to exact z = 1950 mm, plus top header crossbar
    post_l = s3d.at(s3d.box("timber_post_l", 76, 76, 1950), x=-780, y=-40, z=0)
    post_r = s3d.at(s3d.box("timber_post_r", 76, 76, 1950), x=780, y=-40, z=0)
    header_bar = s3d.at(s3d.box("header_bar", 1680, 92, 84), x=0, y=-40, z=1866)

    crates_and_frame = s3d.join(
        crate_l_front, crate_l_back, crate_l_side1, crate_l_side2,
        crate_r_front, crate_r_back, crate_r_side1, crate_r_side2,
        post_l, post_r, header_bar,
    )
    s3d.material(crates_and_frame, *CRATE_PINE)

    # Wide 3-plank wooden counter top spanning exact 1800 x 900 mm at z = 760..816 mm
    plank_1 = s3d.at(s3d.box("counter_plank_1", W, 290, 56), x=0, y=-305, z=760)
    plank_2 = s3d.at(s3d.box("counter_plank_2", W, 290, 56), x=0, y=0, z=760)
    plank_3 = s3d.at(s3d.box("counter_plank_3", W, 290, 56), x=0, y=305, z=760)
    counter_top = s3d.material(s3d.join(plank_1, plank_2, plank_3), *COUNTER_OAK)

    # Taped front cardboard apron panel between the two apple crates
    cardboard_apron = s3d.material(
        s3d.at(s3d.box("cardboard_apron", 720, 28, 620), x=0, y=-380, z=110),
        *CARDBOARD_TAN,
    )

    # Translucent yellow glass lemonade pitcher + ice cube block on the counter (z = 816..1130 mm)
    pitcher_body = s3d.at(s3d.extrude("pitcher_body", s3d.polygon(12, 220), 280), x=-140, y=-60, z=816)
    pitcher_lip = s3d.at(s3d.box("pitcher_spout", 90, 140, 48), x=-140, y=-110, z=1060)
    pitcher_handle = s3d.at(s3d.box("pitcher_handle", 36, 90, 170), x=-270, y=-60, z=880)
    lemonade_pitcher = s3d.material(
        s3d.join(pitcher_body, pitcher_lip, pitcher_handle),
        *LEMON_GLASS,
    )

    # Stacks of red and cyan plastic party cups + tip jar on the counter
    cups_red = s3d.material(
        s3d.join(
            s3d.at(s3d.extrude("cup_stack_r1", s3d.polygon(10, 96), 210), x=280, y=-110, z=816),
            s3d.at(s3d.extrude("cup_single_r2", s3d.polygon(10, 92), 130), x=140, y=-150, z=816),
        ),
        *LETTER_RED,
    )
    cups_cyan = s3d.material(
        s3d.join(
            s3d.at(s3d.extrude("cup_stack_c1", s3d.polygon(10, 96), 185), x=410, y=-80, z=816),
            s3d.at(s3d.extrude("cup_single_c2", s3d.polygon(10, 92), 130), x=-420, y=-120, z=816),
        ),
        *CUP_CYAN,
    )

    # Hanging hand-painted yellow overhead banner board ("LEMONADE 25c", sign_swing, 4.0 kg, revolute X, range=(0, 65))
    # Hangs underneath header_bar (z = 1480..1866 mm)
    sign_board = s3d.material(
        s3d.at(s3d.box("sign_board", 1360, 44, 340), x=0, y=-40, z=1490),
        *SIGN_YELLOW,
    )
    sign_trim_and_text = s3d.material(
        s3d.join(
            s3d.at(s3d.box("sign_letter_bar_1", 1120, 58, 76), x=0, y=-40, z=1690),
            s3d.at(s3d.box("sign_letter_bar_2", 680, 58, 64), x=0, y=-40, z=1560),
        ),
        *LETTER_RED,
    )
    sign_hooks = s3d.material(
        s3d.join(
            s3d.at(s3d.box("sign_hook_l", 44, 52, 46), x=-520, y=-40, z=1820),
            s3d.at(s3d.box("sign_hook_r", 44, 52, 46), x=520, y=-40, z=1820),
        ),
        *STEEL_HOOK,
    )

    sign_group = s3d.group("sign_swing_grp", sign_board, sign_trim_and_text, sign_hooks)
    s3d.joint(
        "sign_swing",
        sign_group,
        on=s3d.bbox(crates_and_frame, "+Z"),
        kind="revolute",
        axis="X",
        range=(0, 65),
    )

    return s3d.assembly(
        "obs_lemonade_stand_destructible",
        crates_and_frame,
        counter_top,
        cardboard_apron,
        lemonade_pitcher,
        cups_red,
        cups_cyan,
        sign_group,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/obs_lemonade_stand_destructible.glb")
