"""Metric curbside parking meter with display and payment-slot detail."""
import sand3d as s3d
from urban_prop_kit import STEEL, DARK, BLUE, WHITE, prop_meta, at_box, at_cylinder, assembly

PIECE_META = prop_meta("urban_parking_meter", "curb.parking_meter", [300, 260], [350, 350, 1350], pedestrianZone="curb edge, not through-walk path")
PIECE_META["no_collider"] = ["meter_display"]


def build():
    foot = s3d.material(at_box("meter_foot", 300, 260, 40), *STEEL)
    pole = s3d.material(at_cylinder("meter_pole", 90, 950, z=40), *STEEL)
    head = s3d.material(at_box("meter_head", 260, 220, 360, z=930), *BLUE)
    display = s3d.material(at_box("meter_display", 170, 18, 100, y=-119, z=1100), *WHITE)
    slot = s3d.material(at_box("meter_payment_slot", 120, 20, 25, y=-120, z=1000), *DARK)
    return assembly("urban_parking_meter", foot, pole, head, display, slot)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_parking_meter.glb")
