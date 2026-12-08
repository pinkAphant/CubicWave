"""16-pad desktop beat-making MPC sampler."""
import sand3d as s3d

HOUSING = ("painted_metal", "#2C3036")
PAD = ("rubber", "#D8DEE6")
LCD = ("light", "#42B8FF")
KNOB = ("aluminium", "#C4CAD0")


def build():
    parts = []
    # Main wedge housing (380 x 310 x 44)
    parts.append(s3d.at(s3d.material(s3d.box("sampler_housing", 380, 310, 44), *HOUSING), z=0))
    # 4x4 grid of backlit rubber trigger pads (top at z=68)
    with s3d.facets(8):
        for r in range(4):
            for c in range(4):
                parts.append(s3d.at(s3d.material(s3d.box(f"pad_{r}_{c}", 48, 48, 24), *PAD), x=-130 + c * 62, y=-95 + r * 62, z=44))
        # 6 Q-link knobs along right side (top at z=68)
        for k in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"q_knob_{k}", 24, 24), *KNOB), x=140, y=-110 + k * 44, z=44))
    # Tilted LCD screen on rear-left
    parts.append(s3d.at(s3d.material(s3d.box("lcd_screen", 110, 70, 12), *LCD), x=-105, y=105, z=44, rx=18))
    return s3d.assembly("hobby_mpc_beat_sampler", *parts)
