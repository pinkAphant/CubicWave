"""Benchtop scrap-motor copper coil rewinder jig."""
import sand3d as s3d

OAK = ("oak", "#7A5836")
STEEL = ("steel", "#3C4044")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    # Oak base plank (680 x 460 x 40 at z=0)
    base = s3d.at(s3d.material(s3d.box("oak_base_plank", 680, 460, 40), *OAK), z=0)
    parts.append(base)

    # Cast steel headstock uprights & bed (z=40..220)
    bed = s3d.at(s3d.material(s3d.box("headstock_bed", 620, 180, 60), *STEEL), x=0, y=60, z=40)
    headstock = s3d.at(s3d.material(s3d.box("headstock_upright", 140, 160, 260), *STEEL), x=-240, y=60, z=100)
    tailstock = s3d.at(s3d.material(s3d.box("tailstock_upright", 110, 140, 200), *STEEL), x=250, y=60, z=100)
    parts.extend([bed, headstock, tailstock])

    # Spoked handwheel on headstock (max X = 340)
    with s3d.facets(14):
        wheel_rim = s3d.at(
            s3d.material(s3d.torus("handwheel_rim", 160, 18), *STEEL),
            x=-240, y=-30, z=230, rx=90,
        )
        wheel_hub = s3d.at(
            s3d.material(s3d.cylinder("handwheel_hub", 44, 40), *STEEL),
            x=-240, y=-10, z=230, rx=90,
        )
        parts.extend([wheel_rim, wheel_hub])

    # Copper wire supply spool on upright spindle (z=100..480)
    with s3d.facets(14):
        spindle = s3d.at(
            s3d.material(s3d.cylinder("spool_spindle", 24, 380), *STEEL),
            x=120, y=60, z=100,
        )
        spool_copper = s3d.at(
            s3d.material(s3d.cylinder("copper_wire_spool", 140, 180), *COPPER),
            x=120, y=60, z=200,
        )
        parts.extend([spindle, spool_copper])

    # Mechanical turns counter dial on headstock front (y=-20)
    with s3d.facets(14):
        counter = s3d.at(
            s3d.material(s3d.cylinder("turns_counter_dial", 76, 24), *STEEL),
            x=-240, y=-20, z=230, rx=90,
        )
        parts.append(counter)

    return s3d.assembly("recycler_motor_coil_rewinder", *parts)
