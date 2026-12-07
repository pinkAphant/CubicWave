"""Parking-lot precast concrete curb wheel stop at z=0 (1800x160x130mm), smashable heavy dynamic prop (PIECE_META dynamic_root=True, dynamic mass 75 kg).

Trapezoidal chamfered concrete bar tapering from 160mm base to 95mm top with angled end bevels, twin recessed bolt pockets containing steel anchor pin heads, and weathered yellow safety paint cap. Materials: concrete, steel, painted_metal.
"""
import sand3d as s3d

W, D, H = 1800, 160, 130
CONCRETE = ("concrete", "#9a958a")
STEEL = ("steel", "#42484f")
PAINT = ("painted_metal", "#f2b728")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "wheel_stop_body",
    "mass_kg": {"wheel_stop_body": 75.0},
    "root_extras": {"propRole": "parking_lot_curb_wheel_stop", "socketType": "prop", "contactDots": []},
}

# Cross-section drawn as (u, v) = (-z, y); ry=90 maps (u, v, w) -> (w, v, -u).
SECTION = [(0, -80), (0, 80), (-15, 80), (-118, 47), (-118, -47), (-15, -80)]


def build():
    # Trapezoidal concrete bar 1800 long, 160 base -> 95 crown, 118 tall (paint cap adds 12).
    body = s3d.at(s3d.extrude("wheel_stop_body", s3d.poly(SECTION), W), ry=90, x=-W / 2)
    # Angled end bevels: 45-deg corner cuts across both top end edges.
    for tag, xe, ang in (("l", -W / 2 + 20, -35), ("r", W / 2 - 20, 35)):
        body = s3d.cut(body, s3d.at(s3d.box(f"end_bevel_{tag}", 60, D + 40, 60), x=xe, z=H - 18, ry=ang))
    body = s3d.material(body, *CONCRETE)

    # Weathered yellow safety paint cap seated on the 95mm crown (inset 10mm from the ends).
    cap = s3d.at(s3d.box("safety_paint_cap", W - 20, 94, 12), z=118)
    # Twin recessed bolt pockets punched through the cap.
    for tag, xp in (("l", -700), ("r", 700)):
        cap = s3d.cut(cap, s3d.at(s3d.box(f"pocket_{tag}", 90, 90, 20), x=xp, z=116))
    cap = s3d.material(cap, *PAINT)

    # Steel anchor pin heads recessed inside the pockets, embedded into the concrete.
    with s3d.facets(8):
        pins = [
            s3d.at(s3d.cylinder(f"lock_pin_{tag}", 40, 23), x=xp, z=104)
            for tag, xp in (("l", -700), ("r", 700))
        ]
    for pin in pins:
        s3d.material(pin, *STEEL)

    return s3d.assembly("barrier_concrete_wheel_stop", body, cap, *pins)
