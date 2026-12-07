"""veh_derby_viking_keg_1p — 1320 x 2600 x 1180 "The Valhalla Cask" Heavy-Weight Colin Khorn Special.

Variation 8 (Wide Heavyweight Brawler Class): Built for Colin Khorn (Canadian-German & 1% Icelandic)!
Massive horizontally mounted oak brewer's beer barrel / mead cask hull with forged iron hoops,
wide open hop-in belly cockpit (extra leg & belly clearance behind the steering post!), front
carved wooden longship dragon prow figurehead, twin Viking round-shields mounted on the sides,
rear twin mead-mug exhaust stacks reaching exact z = 1180 mm, 4 extra-wide heavy brawler wheels
(d = 440 mm, outer X in [-660, +660] = 1320 mm, floor z = 0), and an iron-bound ship's helm
steering wheel (steer_spin, 4.2 kg, revolute Z, 0..90 deg).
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

W, L, H = 1320, 2600, 1180
OAK_CASK = ("oak", "#8a5426")
PINE = ("pine", "#c88a48")
FORGED_IRON = ("steel", "#343a42")
NORDIC_GOLD = ("brass", "#dfa834")
SHIELD_RED = ("painted_metal", "#b42424")
TIRE = ("rubber", "#1b1f24")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 165.0, "steer_spin": 4.2},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_viking_keg_1p",
        "socketType": "floor",
        "driverSignature": "Colin Khorn",
        "contactDots": [
            {"role": "butt", "pos": [0.0, 0.30, -0.34]},
            {"role": "foot_l", "pos": [-0.20, 0.22, 0.44]},
            {"role": "foot_r", "pos": [0.20, 0.22, 0.44]},
            {"role": "hand_l", "pos": [-0.20, 0.68, 0.26]},
            {"role": "hand_r", "pos": [0.20, 0.68, 0.26]},
        ],
    },
}


def build():
    # Heavy oak timber sled runners (Y in [-1300, +1300] = 2600 mm) + hollowed oak beer-cask body
    beam_l = s3d.chamfer(s3d.at(s3d.box("body", 160, 2400, 80), x=-310, y=0, z=180), 16)
    beam_r = s3d.chamfer(s3d.at(s3d.box("beam_r", 160, 2400, 80), x=310, y=0, z=180), 16)
    deck = s3d.at(s3d.box("cask_deck", 880, 2100, 60), x=0, y=0, z=220)
    # Giant coopered oak cask hull with extra-wide cockpit cutout for Colin's powerhouse build
    cask_hull = s3d.chamfer(s3d.at(s3d.box("oak_cask", 920, 1840, 420), x=0, y=20, z=280), 80)
    cockpit_cut = s3d.at(s3d.box("belly_cockpit", 760, 1020, 360), x=0, y=140, z=350)
    hop_cut = s3d.at(s3d.box("hop_cut", 1020, 880, 240), x=0, y=160, z=470)
    cask = s3d.cut(cask_hull, cockpit_cut, hop_cut)
    # Carved Nordic dragon prow stem at Y = -1300 and rear high-back throne seat
    prow_stem = s3d.chamfer(s3d.at(s3d.box("dragon_prow", 140, 420, 480), x=0, y=-1090, z=260), 24)
    prow_snout = s3d.at(s3d.box("dragon_snout", 160, 260, 160), x=0, y=-1170, z=680)
    throne_back = s3d.chamfer(s3d.at(s3d.box("throne_back", 680, 80, 520), x=0, y=640, z=280), 18)
    steer_col = s3d.at(s3d.box("steer_col", 84, 84, 380), x=0, y=-280, z=280)
    body = s3d.join(beam_l, beam_r, deck, cask, prow_stem, prow_snout, throne_back, steer_col)
    s3d.material(body, *OAK_CASK)

    # Forged black iron barrel hoops, axles, and ram bumper
    hoop_f = s3d.at(s3d.box("iron_hoop_f", 944, 64, 430), x=0, y=-720, z=276)
    hoop_m = s3d.at(s3d.box("iron_hoop_m", 944, 64, 430), x=0, y=-340, z=276)
    hoop_r = s3d.at(s3d.box("iron_hoop_r", 944, 64, 430), x=0, y=780, z=276)
    axle_f = s3d.at(s3d.box("axle_f", 1160, 60, 60), x=0, y=-820, z=190)
    axle_r = s3d.at(s3d.box("axle_r", 1160, 60, 60), x=0, y=820, z=190)
    rear_bumper = s3d.at(s3d.box("rear_bumper", 920, 120, 100), x=0, y=1240, z=200)
    iron = s3d.join(hoop_f, hoop_m, hoop_r, axle_f, axle_r, rear_bumper)
    s3d.material(iron, *FORGED_IRON)

    # Twin crimson Viking round-shields mounted on the rear quarters
    sh_l = s3d.at(s3d.extrude("shield_l", s3d.polygon(12, 420), 44),
                  ry=90, x=-504, y=420, z=520)
    sh_r = s3d.at(s3d.extrude("shield_r", s3d.polygon(12, 420), 44),
                  ry=90, x=460, y=420, z=520)
    shields = s3d.join(sh_l, sh_r)
    s3d.material(shields, *SHIELD_RED)

    # Nordic brass shield bosses, dragon horns, and twin tall rear exhaust stacks reaching exact z = 1180 mm
    boss_l = s3d.at(s3d.extrude("boss_l", s3d.polygon(12, 140), 60),
                    ry=90, x=-516, y=420, z=520)
    boss_r = s3d.at(s3d.extrude("boss_r", s3d.polygon(12, 140), 60),
                    ry=90, x=456, y=420, z=520)
    stack_l = s3d.at(s3d.box("horn_stack_l", 110, 110, 480), x=-260, y=880, z=H - 480)
    stack_r = s3d.at(s3d.box("horn_stack_r", 110, 110, 480), x=260, y=880, z=H - 480)
    spigot = s3d.at(s3d.box("front_tap_spigot", 110, 180, 140), x=0, y=-980, z=440)
    gold = s3d.join(boss_l, boss_r, stack_l, stack_r, spigot)
    s3d.material(gold, *NORDIC_GOLD)

    # Four massive 12-gon brawler wheels (d = 440 mm, outer X in [-660, +660] = 1320 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-820, 820):
        for wx, hx in ((-656, -660), (656 - 92, 660 - 100)):
            w = s3d.at(s3d.extrude("brawler_wheel", s3d.polygon(12, 440), 92),
                       ry=90, x=wx, y=wy, z=220)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("brawler_hub", s3d.polygon(12, 220), 100),
                       ry=90, x=hx, y=wy, z=220)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *NORDIC_GOLD)

    # Live ship's helm steering wheel (steer_spin, 4.2 kg, revolute Z, 0..90 deg)
    rim = s3d.at(s3d.extrude("helm_wheel", s3d.polygon(12, 380), 40),
                 x=0, y=-280, z=660)
    hole = s3d.at(s3d.extrude("helm_hole", s3d.polygon(12, 260), 64),
                  x=0, y=-280, z=648)
    rim = s3d.cut(rim, hole)
    spoke_x = s3d.at(s3d.box("spoke_x", 440, 36, 32), x=0, y=-280, z=664)
    spoke_y = s3d.at(s3d.box("spoke_y", 36, 440, 32), x=0, y=-280, z=664)
    steer = s3d.join(rim, spoke_x, spoke_y)
    s3d.material(steer, *NORDIC_GOLD)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("veh_derby_viking_keg_1p", body, iron, shields, gold, wheels, hubs, steer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_viking_keg_1p.glb")
