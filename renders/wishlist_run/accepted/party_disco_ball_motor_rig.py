"""Ceiling-mounted 360mm mirror disco ball with dual pinspots (420x420x640mm)."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
CHROME = ("chrome", "#E2E8F0")
CYAN = ("light", "#38BDF8")
PINK = ("light", "#EC4899")


def build():
    parts = []
    with s3d.facets(8):
        canopy = s3d.at(s3d.material(s3d.cylinder("ceiling_canopy", 140, 40), *STEEL), z=600)
        chain = s3d.at(s3d.material(s3d.cylinder("drop_chain", 24, 120), *STEEL), z=480)
        motor = s3d.at(s3d.material(s3d.cylinder("motor_housing", 110, 90), *STEEL), z=390)
        parts.extend([canopy, chain, motor])
        ball = s3d.at(s3d.material(s3d.sphere("disco_ball", 360), *CHROME), z=30)
        parts.append(s3d.joint("ball_spin", ball, on=s3d.bbox(motor, "-Z"), kind="revolute", axis="Z", range=(0, 360)))
        for sx, mat, tag in ((-1, CYAN, "cyan"), (1, PINK, "pink")):
            arm = s3d.at(s3d.material(s3d.box(f"pin_arm_{tag}", 120, 24, 24), *STEEL), x=sx * 100, z=430)
            can = s3d.at(s3d.material(s3d.cylinder(f"pin_can_{tag}", 90, 110), *STEEL), x=sx * 165, z=320)
            lens = s3d.at(s3d.material(s3d.cylinder(f"pin_lens_{tag}", 76, 16), *mat), x=sx * 165, z=304)
            parts.extend([arm, can, lens])
    return s3d.assembly("party_disco_ball_motor_rig", *parts)
