"""Twin daybed with slatted oak surround and pull-out trundle 2040x1080x880mm, front -Y."""
import sand3d as s3d

OAK = ("oak", "#A67B4C")
FABRIC = ("fabric", "#EAE6DE")
FOAM = ("foam", "#E5E0D6")
STEEL = ("steel", "#2B2F34")


def build():
    parts = []
    # three-sided surround: back wall +Y overlapping arms, seat deck
    back = s3d.at(s3d.material(s3d.box(
        "surround_back", 2000, 90, 866), *OAK), y=490, z=4)
    for sx in (-990, 990):
        parts.append(s3d.at(s3d.material(s3d.box(
            f"surround_arm_{sx}", 60, 1080, 880), *OAK), x=sx, z=0))
    deck = s3d.at(s3d.material(s3d.box(
        "seat_deck", 1920, 960, 60), *OAK), z=300)
    parts += [back, deck]
    # six proud slats on the back panel front face
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(
            f"back_slat_{i}", 300, 20, 620), *OAK),
            x=-804 + i * 320, y=435, z=200))
    # bare upper twin mattress z=360..560
    parts.append(s3d.material(s3d.chamfer(s3d.at(s3d.box(
        "upper_mattress", 1900, 990, 200), z=360), 20), *FABRIC))

    # wheeled trundle on casters, sliding forward -Y
    tr_frame = s3d.at(s3d.material(s3d.box(
        "trundle_frame", 1800, 60, 154), *OAK), y=400, z=60)
    tr_matt = s3d.material(s3d.chamfer(s3d.at(s3d.box(
        "trundle_mattress", 1840, 920, 140), z=80), 16), *FOAM)
    tr_panel = s3d.material(s3d.at(s3d.box(
        "trundle_front_panel", 1900, 40, 300), y=-480, z=0), *OAK)
    casters = [s3d.at(s3d.material(
        s3d.cylinder(f"trundle_caster_{sx}", 60, 60), *STEEL),
        x=sx, y=400, z=0) for sx in (-800, 800)]
    trundle = s3d.group("trundle_slide", tr_frame, tr_matt, tr_panel, *casters)
    s3d.joint("trundle_slide", trundle, on=s3d.bbox(deck, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 820))
    return s3d.assembly("bed_daybed_trundle_oak", *parts, trundle)
