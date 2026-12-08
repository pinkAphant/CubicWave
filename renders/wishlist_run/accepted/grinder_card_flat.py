"""Credit-card sized brushed_steel grater grinder card seated flat at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
DARK = ("steel", "#3A4048")


def build():
    card = s3d.at(s3d.material(s3d.box("grater_card", 86, 54, 10), *STEEL), z=0)
    slot_zone = s3d.at(s3d.material(s3d.box("etched_slot_zone", 56, 28, 4), *DARK), z=10)
    return s3d.assembly("grinder_card_flat", card, slot_zone)
