"""1950s stand-up milk delivery truck with open-sided cab stepwells."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE6D8")
RED = ("painted_metal", "#B83228")
CHROME = ("chrome", "#CFD6DC")
TIRE = ("rubber", "#222426")
GLASS = ("glass", "#B8D4DC")
STEEL = ("steel", "#3A3E42")


def build():
    parts = []
    # Four 14-facet tires (d=620, z=0..620)
    with s3d.facets(14):
        for i, (tx, ty) in enumerate(((-820, -1380), (820, -1380), (-820, 1320), (820, 1320))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{i}", 620, 240), *TIRE), x=tx, y=ty, z=310, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hubcap_{i}", 320, 260), *CHROME), x=tx, y=ty, z=310, rx=90))

    # Chassis floor pan (z=220..300)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_pan", 1640, 4200, 80), *STEEL), z=220))

    # Front rounded nose & hood (y=-2210..-620)
    parts.append(s3d.at(s3d.material(s3d.box("front_nose", 1720, 1590, 720), *CREAM), y=-1415, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("hood_cowl", 1680, 1590, 120), *CREAM), y=-1415, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_grille", 960, 36, 420), *CHROME), y=-2210, z=480))

    # Open-sided cab stepwells (y=-620..+560)
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 1760, 1180, 60), *CREAM), y=-30, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("cab_rear_wall", 1760, 60, 1120), *CREAM), y=530, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("windshield_frame", 1720, 60, 760), *CREAM), y=-620, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("windshield_glass", 1480, 20, 560), *GLASS), y=-620, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("roof_canopy", 1880, 1240, 80), *CREAM), y=-30, z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("roof_pillar_l", 60, 60, 760), *CREAM), x=-860, y=-620, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("roof_pillar_r", 60, 60, 760), *CREAM), x=860, y=-620, z=1140))

    # Rear insulated milk box (y=560..2210)
    parts.append(s3d.at(s3d.material(s3d.box("milk_box_body", 1800, 1650, 1800), *CREAM), y=1385, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("milk_box_trim", 1820, 1670, 120), *RED), y=1385, z=1100))

    return s3d.assembly("roadtrip_milk_delivery_van", *parts)
