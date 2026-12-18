"""Checkpoint motorized boom-barrier gate with counterweight boom arm."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D4A624")
ALUM = ("aluminium", "#E4E2DA")
RED = ("painted_metal", "#C43228")
STEEL = ("steel", "#34383E")
BLACK = ("painted_metal", "#222428")


def build():
    parts = []
    # Base plate seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("pedestal_base_plate", 480, 480, 40), *STEEL), z=0)
    pedestal = s3d.at(s3d.material(s3d.box("motor_pedestal_cabinet", 420, 420, 920), *YELLOW), z=40)
    vent_panel = s3d.at(s3d.material(s3d.box("pedestal_vent_panel", 240, 24, 320), *BLACK), y=-214, z=240)
    parts.extend([base_plate, pedestal, vent_panel])

    # Counterweight boom arm on revolute joint (axis='Y', range=(0, 88))
    with s3d.facets(12):
        hinge_boss = s3d.at(s3d.material(s3d.cylinder("boom_hinge_boss", 140, 160), *STEEL), x=-200, z=820, ry=90)
        boom_bar = s3d.at(s3d.material(s3d.cylinder("boom_arm_bar", 76, 2400), *ALUM), x=-220, z=820, ry=90)
        counterweight = s3d.at(s3d.material(s3d.box("boom_counterweight", 180, 140, 180), *RED), x=-220, z=730)
        stripe_1 = s3d.at(s3d.material(s3d.box("boom_red_stripe_1", 180, 96, 96), *RED), x=320, z=772)
        stripe_2 = s3d.at(s3d.material(s3d.box("boom_red_stripe_2", 180, 96, 96), *RED), x=920, z=772)
        stripe_3 = s3d.at(s3d.material(s3d.box("boom_red_stripe_3", 180, 96, 96), *RED), x=1520, z=772)
        boom_group = s3d.group("boom_arm_group", hinge_boss, boom_bar, counterweight, stripe_1, stripe_2, stripe_3)
        parts.append(s3d.joint("boom_arm_hinge", boom_group, on=s3d.bbox(pedestal, "+X-Z"), kind="revolute", axis="Y", range=(0, 88)))

    return s3d.assembly("security_boom_barrier_gate", *parts)
