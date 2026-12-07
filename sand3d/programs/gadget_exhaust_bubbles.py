"""gadget_exhaust_bubbles — 360 x 520 x 780 Soap-Bubble Blower Exhaust Pipe (6.5 kg).

Teal soap-suds reservoir tank + brass crank manifold + flared trumpet exhaust horn
crowned by a ring of translucent iridescent pink/cyan floating soap-bubble spheres
(opacity=0.45, emission=1.2) rising to z = 780 mm! Includes "vfxEmitter": "bubbles"
in root_extras. Click-clack impact-breakaway derby gadget.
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

W, D, H = 360, 520, 780
TEAL_TANK = ("painted_metal", "#008b8b")
BRASS = ("brass", "#d4af37")
STEEL = ("brushed_steel", "#7d8790")
BUBBLE_PINK = ("glass", "#ff66cc")
BUBBLE_CYAN = ("glass", "#48e5ff")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 6.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "gadget_exhaust_bubbles",
        "socketType": "gadget_mount",
        "breakImpulseNs": 52.0,
        "vfxEmitter": "bubbles",
    },
}


def _bubble_sphere(name, d, x, y, z):
    """Low-poly 3-band faceted 12-gon soap-bubble sphere of exact height d (z .. z+d)."""
    h_end = round(d * 0.22)
    h_mid = d - 2 * h_end
    d_end = round(d * 0.72)
    bot = s3d.at(s3d.extrude(f"{name}_b", s3d.polygon(12, d_end), h_end),
                 x=x, y=y, z=z)
    mid = s3d.at(s3d.extrude(f"{name}_m", s3d.polygon(12, d), h_mid),
                 x=x, y=y, z=z + h_end)
    top = s3d.at(s3d.extrude(f"{name}_t", s3d.polygon(12, d_end), h_end),
                 x=x, y=y, z=z + h_end + h_mid)
    return s3d.join(bot, mid, top)


def build():
    # Teal soap-suds reservoir tank + click-clack base cradle spanning X=360, Y=520
    # X in [-180, +180] = 360 mm; Y in [-260, +260] = 520 mm; Z floor at 0
    base_clamp = s3d.chamfer(s3d.box("body", W, D, 54), 10)
    tank_drum = s3d.chamfer(s3d.at(s3d.box("suds_tank", 300, 340, 210), y=-40, z=54), 24)
    fill_cap = s3d.at(s3d.extrude("suds_cap", s3d.polygon(12, 96), 36), y=-120, z=264)
    body = s3d.join(base_clamp, tank_drum, fill_cap)
    s3d.material(body, *TEAL_TANK)

    # Steel mounting straps & side gauge
    strap_f = s3d.at(s3d.box("strap_f", 320, 36, 220), y=-130, z=54)
    strap_r = s3d.at(s3d.box("strap_r", 320, 36, 220), y=50, z=54)
    straps = s3d.material(s3d.join(strap_f, strap_r), *STEEL)

    # Brass crank manifold + vertical riser + flared trumpet exhaust horn
    manifold = s3d.chamfer(s3d.at(s3d.box("crank_manifold", 200, 220, 120), y=120, z=120), 12)
    crank_arm = s3d.at(s3d.box("crank_wheel", 240, 36, 36), y=200, z=165)
    riser = s3d.at(s3d.extrude("horn_riser", s3d.polygon(12, 110), 210), y=100, z=240)
    flare_mid = s3d.at(s3d.extrude("horn_flare_mid", s3d.polygon(12, 180), 70), y=100, z=450)
    flare_top = s3d.at(s3d.extrude("horn_bell", s3d.polygon(12, 260), 50), y=100, z=520)
    wand_ring = s3d.at(s3d.box("bubble_wand_rim", 220, 220, 18), y=100, z=570)
    brass_work = s3d.material(
        s3d.join(manifold, crank_arm, riser, flare_mid, flare_top, wand_ring),
        *BRASS)

    # Crown ring of translucent iridescent pink & cyan floating soap-bubble spheres
    # (opacity=0.45, emission=1.2) rising to exact z = 780 mm!
    b_pink_1 = _bubble_sphere("bubble_p1", 110, x=-70, y=60, z=580)
    b_pink_2 = _bubble_sphere("bubble_p2", 90, x=75, y=145, z=620)
    # Top bubble: diameter 120 mm placed at z = 660 -> top reaches exact 660 + 120 = 780 mm!
    b_pink_top = _bubble_sphere("bubble_ptop", 120, x=0, y=100, z=660)
    bubbles_pink = s3d.material(
        s3d.join(b_pink_1, b_pink_2, b_pink_top),
        *BUBBLE_PINK, opacity=0.45, emission=1.2)

    b_cyan_1 = _bubble_sphere("bubble_c1", 100, x=65, y=55, z=590)
    b_cyan_2 = _bubble_sphere("bubble_c2", 96, x=-65, y=145, z=635)
    bubbles_cyan = s3d.material(
        s3d.join(b_cyan_1, b_cyan_2),
        *BUBBLE_CYAN, opacity=0.45, emission=1.2)

    return s3d.assembly("gadget_exhaust_bubbles",
                        body, straps, brass_work, bubbles_pink, bubbles_cyan)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gadget_exhaust_bubbles.glb")
