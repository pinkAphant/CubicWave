"""Dragonfire Pressure Boiler 940x780x1380 mm seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2E2A2C")
COPPER = ("copper", "#C8723A")
FIRE = ("light", "#FF4818")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Twin steel skids at z=0
    for i, sx in enumerate((-320, 320)):
        skid = s3d.at(s3d.material(s3d.box("boiler_skid_%d" % i, 80, 780, 60), *STEEL), x=sx, z=0)
        parts.append(skid)

    # Horizontal riveted steel boiler drum (d=560, len=940, center z=420)
    with s3d.facets(12):
        drum = s3d.at(s3d.material(s3d.cylinder("boiler_drum", 560, 940), *STEEL), x=-470, z=420, ry=90)
        parts.append(drum)

    # Copper firebox door + glowing ember grate on front (-Y)
    firebox = s3d.at(s3d.material(s3d.box("copper_firebox", 320, 60, 260), *COPPER), x=0, y=-290, z=180)
    embers = s3d.at(s3d.material(s3d.box("ember_grate", 220, 20, 140), *FIRE), x=0, y=-310, z=220)
    parts.extend([firebox, embers])

    # Brass whistle stack + pressure gauge on top
    with s3d.facets(10):
        stack = s3d.at(s3d.material(s3d.cylinder("whistle_stack", 110, 420), *BRASS), x=220, z=680)
        cap = s3d.at(s3d.material(s3d.cone("whistle_cap", 150, 90, d2=40), *BRASS), x=220, z=1100)
        gauge = s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 140, 50), *BRASS), x=-220, y=-260, z=560, rx=90)
        parts.extend([stack, cap, gauge])

    # Dual side valves
    for i, sx in enumerate((-1, 1)):
        with s3d.facets(8):
            valve = s3d.at(s3d.material(s3d.cylinder("side_valve_%d" % i, 90, 120), *BRASS), x=sx * 420, y=120, z=420, ry=sx * 90)
            parts.append(valve)

    return s3d.assembly("alchemy_dragonfire_boiler", *parts)
