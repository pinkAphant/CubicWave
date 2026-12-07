"""awning_door_hood_1800 — 1800x1050x520 mm contemporary fixed cantilevered front-entry rain hood.

Fixed non-operable static canopy seated at z=0: a dark `aluminium` (#2e333a) extruded ledger
plate and perimeter frame carry a 16 mm frosted `glass` (#badbf0, opacity 0.55) pitched rain
pane, supported by twin diagonal `brushed_steel` (#bcc3ca) tension tie-rods and clevis wall
mounts (`s3d.facets(8)`). Wall plane at Y=-525, canopy projecting toward +Y.
"""
import sand3d as s3d

W, D, H = 1800, 1050, 520
ALUM = ("aluminium", "#2e333a")
GLASS = ("glass", "#badbf0")
STEEL = ("brushed_steel", "#bcc3ca")

# pitched pane section, (y, z): 16 mm thick, back edge high on the ledger
PANE = [(-465, 284), (465, 104), (465, 120), (-465, 300)]


def build():
    parts = [s3d.material(
        s3d.at(s3d.box("hood_ledger", W, 60, H), y=-495, z=0), *ALUM)]

    # perimeter frame: side rails + front rail
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"hood_side_rail_{tag}", 60, 930, 60), x=sx * 870, y=0, z=40), *ALUM))
    parts.append(s3d.material(
        s3d.at(s3d.box("hood_front_rail", W, 60, 60), y=495, z=40), *ALUM))

    # 16 mm frosted pitched rain pane
    pane = s3d.extrude("rain_pane", s3d.poly([(-zz, yy) for yy, zz in PANE]), 1680)
    pane = s3d.at(pane, ry=90, x=-840)
    parts.append(s3d.material(pane, *GLASS, opacity=0.55))

    # twin diagonal tension tie-rods + clevis wall mounts
    with s3d.facets(8):
        for sx, tag in ((-1, "l"), (1, "r")):
            rod = s3d.wire(f"tie_rod_{tag}",
                           [(sx * 600, -455, 495), (sx * 600, 480, 110)], 24)
            parts.append(s3d.material(rod, *STEEL))
            parts.append(s3d.material(
                s3d.at(s3d.box(f"clevis_plate_{tag}", 140, 50, 120), x=sx * 600, y=-440, z=396), *STEEL))
            pin = s3d.at(s3d.cylinder(f"clevis_pin_{tag}", 40, 70), x=sx * 600, y=-440, z=440, rx=90)
            parts.append(s3d.material(pin, *STEEL))
    return s3d.assembly("awning_door_hood_1800", *parts)
