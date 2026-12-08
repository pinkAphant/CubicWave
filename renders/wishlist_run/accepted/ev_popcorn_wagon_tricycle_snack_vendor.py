"""Stylized low-poly tricycle popcorn snack vendor with insulated chest and striped umbrella."""
import sand3d as s3d

BODY_BLUE = ("painted_metal", "#2E78A8")
STEEL = ("steel", "#D8DEE4")
RUBBER = ("rubber", "#22252A")
LEATHER = ("leather", "#5A3820")
CHROME = ("chrome", "#CFD6DC")
CANOPY_RED = ("painted_metal", "#D6342C")
CANOPY_CREAM = ("painted_metal", "#F4EEDB")


def build():
    parts = []
    with s3d.facets(12):
        # Three wheels (rear left, rear right, front) at z=0
        for wx, wy, tag in ((-620, -420, "fl"), (-620, 420, "rl"), (680, 0, "fr")):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"wheel_{tag}", 340, 60), *RUBBER), x=wx, y=wy - 30, z=170, rx=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"hub_{tag}", 120, 76), *CHROME), x=wx, y=wy - 38, z=170, rx=90)
            parts.extend([wheel, hub])

    # Main tricycle chassis frame & rear cargo deck (z=220..320)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_frame", 1480, 180, 80), *BODY_BLUE), x=20, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rear_cargo_deck", 620, 560, 60), *BODY_BLUE), x=-520, z=300))

    # Front insulated steel snack chest (z=360..860)
    parts.append(s3d.at(s3d.material(s3d.box("snack_chest", 560, 480, 500), *STEEL), x=120, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("chest_lid_trim", 580, 500, 40), *CHROME), x=120, z=860))

    # Leather saddle seat & handlebars (z=860..1120)
    parts.append(s3d.at(s3d.material(s3d.box("saddle_seat", 280, 200, 80), *LEATHER), x=-320, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("handlebar_stem", 60, 60, 320), *CHROME), x=560, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("handlebar_grip", 60, 480, 40), *RUBBER), x=560, z=1160))

    # Umbrella pole & striped canopy (z=1180..1900)
    parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_pole", 48, 720), *CHROME), x=-120, z=1180))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("canopy_red", 920, 220, d2=120), *CANOPY_RED), x=-120, z=1680))
        parts.append(s3d.at(s3d.material(s3d.cone("canopy_cream", 620, 120, d2=240), *CANOPY_CREAM), x=-120, z=1780))

    return s3d.assembly("ev_popcorn_wagon_tricycle_snack_vendor", *parts)
