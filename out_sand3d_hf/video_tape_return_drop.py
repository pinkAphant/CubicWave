"""Heavy indoor video-rental VHS/DVD return drop-box bin with hinged flap and door."""
import sand3d as s3d

BLUE = ("painted_metal", "#224A8C")
STEEL = ("brushed_steel", "#B8C0C8")
FOAM = ("foam", "#686E74")
BRASS = ("brass", "#D4A446")

WIDTH = 580
DEPTH = 536
HEIGHT = 1180


def build():
    parts = []
    # Royal-blue armored bin body (z=0..1020) hollowed inside
    bin_outer = s3d.at(
        s3d.material(s3d.box("drop_bin_body", WIDTH, DEPTH, 1020), *BLUE),
        z=0,
    )
    bin_cav = s3d.at(
        s3d.box("drop_bin_cavity", WIDTH - 48, DEPTH - 48, 860),
        z=40,
    )
    bin_body = s3d.cut(bin_outer, bin_cav)
    parts.append(bin_body)

    # Sloped hood top (z=1020..1180)
    hood = s3d.at(
        s3d.material(s3d.wedge("drop_bin_hood", WIDTH, DEPTH, 160), *BLUE),
        z=1020,
    )
    parts.append(hood)

    # Grey foam cushion at bottom of interior
    foam_pad = s3d.at(
        s3d.material(s3d.box("drop_bin_foam_pad", WIDTH - 60, DEPTH - 60, 40), *FOAM),
        z=40,
    )
    parts.append(foam_pad)

    # Brushed-steel tape-deposit flap on front (-Y) hinged via drop_flap
    flap_plate = s3d.at(
        s3d.material(s3d.box("drop_deposit_flap", 380, 20, 140), *STEEL),
        y=-(DEPTH // 2 - 6),
        z=840,
    )
    flap_handle = s3d.at(
        s3d.material(s3d.box("drop_flap_handle", 140, 14, 18), *BRASS),
        y=-(DEPTH // 2 + 6),
        z=860,
    )
    flap_group = s3d.group("drop_flap_group", flap_plate, flap_handle)
    flap_joint = s3d.joint(
        "drop_flap",
        flap_group,
        on=s3d.bbox(bin_body, "-Y"),
        kind="revolute",
        axis="X",
        range=(-75, 0),
    )
    parts.append(flap_joint)

    # Lower clerk retrieval door on back (+Y) with padlock hasp via retrieval_door
    door_plate = s3d.at(
        s3d.material(s3d.box("retrieval_door_plate", 420, 20, 480), *BLUE),
        y=DEPTH // 2 - 6,
        z=60,
    )
    hasp = s3d.at(
        s3d.material(s3d.box("retrieval_padlock_hasp", 32, 16, 64), *BRASS),
        x=-160,
        y=DEPTH // 2 + 6,
        z=260,
    )
    door_group = s3d.group("retrieval_door_group", door_plate, hasp)
    door_joint = s3d.joint(
        "retrieval_door",
        door_group,
        on=s3d.bbox(bin_body, "+X+Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )
    parts.append(door_joint)

    return s3d.assembly("video_tape_return_drop", *parts)
