"""Freestanding brushed steel toilet paper dispenser with reserve rolls 200x200x660mm."""
import sand3d as s3d

STEEL = ("brushed_steel", "#A8B0B7")
TISSUE = ("fabric", "#F5F4F0")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder(
            "weighted_base_disc", 200, 24), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder(
            "upright_pole", 22, 638), *STEEL), z=22))
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(
                f"reserve_roll_{i}", 115, 110), *TISSUE), z=24 + i * 110))
        parts.append(s3d.material(s3d.wire(
            "dispenser_arm", [(0, 0, 600), (70, 0, 600)], 18), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder(
            "active_roll", 115, 100), *TISSUE), x=40, z=600, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box(
            "hanging_sheet", 96, 10, 110), *TISSUE), x=40, y=-54, z=490))
    return s3d.assembly("tp_holder_stand_reserve", *parts)
