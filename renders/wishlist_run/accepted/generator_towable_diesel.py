"""Single-axle towable diesel generator trailer with A-frame hitch and louvered canopy."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
RUBBER = ("rubber", "#222426")
YELLOW = ("painted_metal", "#C89A28")
DARK = ("painted_metal", "#24282C")

W, D, H = 1450, 2350, 1480


def build():
    parts = []
    # Two pneumatic tires seated at z=0 (d=420, rx=90 centers Z at 210)
    with s3d.facets(16):
        for side, tx in [("left", -585), ("right", 585)]:
            tire = s3d.at(s3d.material(s3d.cylinder(f"trailer_tire_{side}", 420, 180), *RUBBER), x=tx, y=250, z=210, rx=90)
            parts.append(tire)

    # A-frame hitch chassis + tongue beam (y=-1175..+1175 = 2350 mm)
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", 1120, 1820, 90), *STEEL), y=120, z=210)
    tongue = s3d.at(s3d.material(s3d.box("a_frame_tongue", 120, 520, 80), *STEEL), y=-915, z=220)
    coupler = s3d.at(s3d.material(s3d.box("tow_coupler", 140, 160, 110), *DARK), y=-1095, z=210)
    parts.extend([chassis, tongue, coupler])

    # Yellow canopy genset enclosure (1320 x 1420 x 1180 at z=300..1480)
    canopy = s3d.at(s3d.material(s3d.box("genset_canopy", 1320, 1420, 1180), *YELLOW), y=180, z=300)
    parts.append(canopy)

    # Louvered intake vents on -Y front face
    for i in range(4):
        louver = s3d.at(s3d.material(s3d.box(f"intake_louver_{i}", 960, 24, 44), *DARK), y=-538, z=420 + i * 110)
        parts.append(louver)

    # Top exhaust muffler + stack reaching z=1480
    with s3d.facets(12):
        muffler = s3d.at(s3d.material(s3d.cylinder("exhaust_muffler", 160, 320), *DARK), x=420, y=420, z=1320)
        stack = s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 90, 180), *STEEL), x=420, y=420, z=1300)
        parts.extend([muffler, stack])

    return s3d.assembly("generator_towable_diesel", *parts)
