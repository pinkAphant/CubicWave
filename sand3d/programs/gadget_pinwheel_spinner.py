"""gadget_pinwheel_spinner — 500 x 240 x 800 Giant Carnival Pinwheel Hood/Roof Spinner.

Bolt-on wooden/steel clamp base + vertical dowel mast (body, 2.5 kg) supporting a
4-blade multicolor folded-paper/tin pinwheel rotor (pinwheel_spin, 1.2 kg, revolute Y,
range=(0, 90), diameter 500 mm in X/Z, top at z = 800 mm, alternating crimson #b81d24,
gold #f2b705, cyan #00a8e8, and lime #52b788). Click-clack impact-breakaway derby gadget.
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

W, D, H = 500, 240, 800
STEEL = ("brushed_steel", "#8a949e")
WOOD = ("oak", "#b87a3d")
BRASS = ("brass", "#d4af37")
CRIMSON = ("painted_metal", "#b81d24")
GOLD = ("painted_metal", "#f2b705")
CYAN = ("painted_metal", "#00a8e8")
LIME = ("painted_metal", "#52b788")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 2.5, "pinwheel_spin": 1.2},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "gadget_pinwheel_spinner",
        "socketType": "gadget_mount",
        "breakImpulseNs": 38.0,
    },
}


def build():
    # Bolt-on steel/wooden click-clack clamp base (Y in [-120, +120] = 240 mm, floor z = 0)
    clamp_jaw = s3d.chamfer(s3d.box("body", 180, D, 48), 8)
    clamp_block = s3d.chamfer(s3d.at(s3d.box("wood_saddle", 140, 180, 56), z=48), 8)
    bolt_l = s3d.at(s3d.box("clamp_bolt_l", 28, 28, 72), x=-64, y=-80, z=0)
    bolt_r = s3d.at(s3d.box("clamp_bolt_r", 28, 28, 72), x=64, y=-80, z=0)
    # Vertical dowel mast rising to rotor hub at z = 550 mm
    mast = s3d.at(s3d.box("dowel_mast", 42, 42, 470), y=20, z=104)
    collar = s3d.at(s3d.box("mast_collar", 64, 72, 64), y=0, z=518)
    axle_pin = s3d.at(s3d.box("axle_pin", 28, 120, 28), y=-40, z=536)
    body = s3d.join(clamp_jaw, bolt_l, bolt_r, collar, axle_pin)
    s3d.material(body, *STEEL)

    wood_mast = s3d.join(clamp_block, mast)
    s3d.material(wood_mast, *WOOD)

    # 4-blade multicolor folded-paper/tin pinwheel rotor centered at (x=0, z=550),
    # diameter 500 mm -> X in [-250, +250] = 500 mm, Z in [300, 800] (top at z = 800 mm)
    # Blade 1 (+Z top blade, reaching z = 800 mm): crimson #b81d24
    b_top_main = s3d.at(s3d.box("blade_top", 120, 22, 250), x=40, y=-68, z=550)
    b_top_fold = s3d.at(s3d.box("fold_top", 76, 36, 170), x=-12, y=-82, z=570)
    blade_crimson = s3d.material(s3d.join(b_top_main, b_top_fold), *CRIMSON)

    # Blade 2 (+X right blade, reaching x = +250 mm): gold #f2b705
    b_right_main = s3d.at(s3d.box("blade_right", 250, 22, 120), x=125, y=-68, z=450)
    b_right_fold = s3d.at(s3d.box("fold_right", 170, 36, 76), x=105, y=-82, z=526)
    blade_gold = s3d.material(s3d.join(b_right_main, b_right_fold), *GOLD)

    # Blade 3 (-Z bottom blade, reaching z = 300 mm): cyan #00a8e8
    b_bot_main = s3d.at(s3d.box("blade_bot", 120, 22, 250), x=-40, y=-68, z=300)
    b_bot_fold = s3d.at(s3d.box("fold_bot", 76, 36, 170), x=12, y=-82, z=360)
    blade_cyan = s3d.material(s3d.join(b_bot_main, b_bot_fold), *CYAN)

    # Blade 4 (-X left blade, reaching x = -250 mm): lime #52b788
    b_left_main = s3d.at(s3d.box("blade_left", 250, 22, 120), x=-125, y=-68, z=530)
    b_left_fold = s3d.at(s3d.box("fold_left", 170, 36, 76), x=-105, y=-82, z=498)
    blade_lime = s3d.material(s3d.join(b_left_main, b_left_fold), *LIME)

    # Brass center spinner cap
    hub_cap = s3d.material(
        s3d.at(s3d.extrude("rotor_hub", s3d.polygon(12, 92), 44), rx=90, y=-54, z=550),
        *BRASS)

    rotor = s3d.group("pinwheel_rotor",
                      blade_crimson, blade_gold, blade_cyan, blade_lime, hub_cap)
    s3d.joint("pinwheel_spin", rotor, on=s3d.bbox(body, "-Y"),
              kind="revolute", axis="Y", range=(0, 90))

    return s3d.assembly("gadget_pinwheel_spinner", body, wood_mast, rotor)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gadget_pinwheel_spinner.glb")
