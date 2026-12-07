"""Angled tabletop analog polysynth groovebox with walnut cheeks, mini keys, and amber sequencer."""
import sand3d as s3d

STEEL = ("brushed_steel", "#363B42")
WALNUT = ("walnut", "#6A4326")
WHITE_KEY = ("glossy_plastic", "#F3F2EC")
BLACK_KEY = ("plastic", "#1B1E22")
KNOB_RUBBER = ("rubber", "#23262A")
AMBER_LED = ("light", "#FFB238")
CAP_RED = ("plastic", "#D94A38")

W, D, H = 560, 300, 114


def build():
    parts = []
    for side, cx in (("left", -269), ("right", 269)):
        cheek = s3d.at(
            s3d.material(s3d.box(f"walnut_cheek_{side}", 22, 300, 114), *WALNUT),
            x=cx, y=0, z=0,
        )
        parts.append(cheek)

    base_box = s3d.at(s3d.material(s3d.box("steel_base_chassis", 516, 294, 48), *STEEL), x=0, y=0, z=0)
    sloped_top = s3d.at(s3d.material(s3d.box("sloped_steel_deck", 508, 286, 44), *STEEL), x=0, y=4, z=32, rx=12)
    parts.extend([base_box, sloped_top])

    keybed = s3d.at(s3d.material(s3d.box("mini_white_keybed", 496, 68, 18), *WHITE_KEY), x=0, y=-104, z=44)
    parts.append(keybed)
    for b_i in range(6):
        bx = -185 + b_i * 74
        bkey = s3d.at(s3d.material(s3d.box(f"mini_black_cluster_{b_i+1}", 40, 42, 14), *BLACK_KEY), x=bx, y=-88, z=58)
        parts.append(bkey)

    with s3d.facets(6):
        for r_i, (ry, rz) in enumerate(((46, 80), (94, 90))):
            for c_i in range(6):
                kx = -200 + c_i * 80
                knob = s3d.at(
                    s3d.material(s3d.cylinder(f"synth_knob_r{r_i+1}_c{c_i+1}", 20, 22), *KNOB_RUBBER),
                    x=kx, y=ry, z=rz,
                )
                parts.append(knob)
        for c_i in range(4):
            kx = -150 + c_i * 100
            cap = s3d.at(
                s3d.material(s3d.cylinder(f"colored_cap_{c_i+1}", 20, 22), *CAP_RED),
                x=kx, y=2, z=72,
            )
            parts.append(cap)

    for s_i in range(8):
        sx = -210 + s_i * 60
        btn = s3d.at(
            s3d.material(s3d.box(f"sequencer_step_{s_i+1}", 28, 22, 16), *AMBER_LED),
            x=sx, y=-36, z=62,
        )
        parts.append(btn)

    return s3d.assembly("inst_synth_modular_desktop", *parts)
