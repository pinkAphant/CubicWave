"""gadget_party_disco_neon — 480 x 480 x 720 2AM Party Neon Halo & Faceted Mirror-Ball Mast.

Base mount + glowing magenta/cyan neon ring frame (body, 4.5 kg, emission=1.8)
suspending a faceted 12-gon chrome disco mirror ball + party strobe fins
(disco_spin, 2.0 kg, revolute Z, range=(0, 90)). Click-clack impact-breakaway derby gadget.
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

W, D, H = 480, 480, 720
DARK_STEEL = ("painted_metal", "#1c2028")
CHROME = ("chrome", "#e6eef8")
NEON_MAGENTA = ("plastic", "#ff00a0")
NEON_CYAN = ("plastic", "#00f0ff")
STROBE_GOLD = ("plastic", "#ffd000")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 4.5, "disco_spin": 2.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "gadget_party_disco_neon",
        "socketType": "gadget_mount",
        "breakImpulseNs": 44.0,
    },
}


def build():
    # Base mount + vertical mast + overhead suspension arch reaching z = 720 mm
    base_clamp = s3d.chamfer(s3d.box("body", 260, 260, 56), 10)
    mast_col = s3d.at(s3d.box("mast_col", 64, 64, 184), z=56)
    # Twin side riser arms supporting the top halo crown at z = 720 mm
    arch_l = s3d.at(s3d.box("arch_l", 44, 56, 440), x=-218, z=240)
    arch_r = s3d.at(s3d.box("arch_r", 44, 56, 440), x=218, z=240)
    crown_bridge = s3d.chamfer(s3d.at(s3d.box("crown_bridge", W, 80, 40), z=680), 8)
    body = s3d.join(base_clamp, mast_col, arch_l, arch_r, crown_bridge)
    s3d.material(body, *DARK_STEEL)

    # Glowing magenta & cyan 12-gon horizontal neon halo rings spanning X = 480, Y = 480
    halo_outer = s3d.at(s3d.extrude("halo_magenta", s3d.polygon(12, W), 36), z=220)
    halo_cut = s3d.at(s3d.extrude("halo_cut", s3d.polygon(12, 396), 60), z=208)
    halo_outer = s3d.cut(halo_outer, halo_cut)
    s3d.material(halo_outer, *NEON_MAGENTA, emission=1.8)

    halo_top = s3d.at(s3d.extrude("halo_cyan", s3d.polygon(12, W), 32), z=648)
    halo_top_cut = s3d.at(s3d.extrude("halo_top_cut", s3d.polygon(12, 404), 56), z=636)
    halo_top = s3d.cut(halo_top, halo_top_cut)
    s3d.material(halo_top, *NEON_CYAN, emission=1.8)

    # Faceted 12-gon tiered chrome disco mirror ball + party strobe fins (disco_spin)
    # Centered around z = 450 mm inside the neon frame
    spindle = s3d.at(s3d.box("disco_spindle", 32, 32, 400), z=260)
    tier_mid = s3d.at(s3d.extrude("ball_equator", s3d.polygon(12, 260), 96), z=402)
    tier_hi = s3d.at(s3d.extrude("ball_upper", s3d.polygon(12, 216), 56), z=498)
    tier_lo = s3d.at(s3d.extrude("ball_lower", s3d.polygon(12, 216), 56), z=346)
    tier_top = s3d.at(s3d.extrude("ball_crown", s3d.polygon(12, 148), 38), z=554)
    tier_bot = s3d.at(s3d.extrude("ball_base", s3d.polygon(12, 148), 38), z=308)
    mirror_ball = s3d.material(
        s3d.join(spindle, tier_mid, tier_hi, tier_lo, tier_top, tier_bot),
        *CHROME)

    # 4 radiating party strobe fins around the mirror ball
    fin_x = s3d.at(s3d.box("strobe_fin_x", 360, 24, 72), z=414)
    fin_y = s3d.at(s3d.box("strobe_fin_y", 24, 360, 72), z=414)
    strobe_fins = s3d.material(s3d.join(fin_x, fin_y), *STROBE_GOLD, emission=1.8)

    disco_rotor = s3d.group("disco_rotor", mirror_ball, strobe_fins)
    s3d.joint("disco_spin", disco_rotor, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("gadget_party_disco_neon",
                        body, halo_outer, halo_top, disco_rotor)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gadget_party_disco_neon.glb")
