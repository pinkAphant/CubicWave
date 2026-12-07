"""Armored steel bill-to-quarter coin changer machine on pedestal."""
import sand3d as s3d

STEEL = ("steel", "#343A42")
COBALT = ("painted_metal", "#234E8C")
CHROME = ("chrome", "#D0D6DC")
VALIDATOR = ("light", "#34D058")
HEADER_RED = ("light", "#FF3B30")


def build():
    # Bolted floor pedestal (z=0..720)
    flange = s3d.at(
        s3d.material(s3d.box("pedestal_flange", 460, 440, 24), *STEEL),
        z=0,
    )
    pedestal = s3d.at(
        s3d.material(s3d.box("pedestal_column", 380, 360, 696), *STEEL),
        z=24,
    )

    # Hollowed cobalt safe box (z=720..1480)
    safe_outer = s3d.at(
        s3d.material(s3d.box("safe_box", 460, 420, 760), *COBALT),
        y=10,
        z=720,
    )
    safe_cavity = s3d.at(
        s3d.box("safe_cavity", 380, 340, 640),
        y=-40,
        z=760,
    )
    safe_box = s3d.cut(safe_outer, safe_cavity)

    # Glowing red CHANGE header plaque at top front
    header = s3d.at(
        s3d.material(s3d.box("change_header_plaque", 340, 12, 74), *HEADER_RED),
        y=-202,
        z=1380,
    )

    # Hinged steel front service door with coin cup, bill validator, and T-handle
    door_slab = s3d.at(
        s3d.material(s3d.box("service_door_slab", 400, 18, 600), *COBALT),
        y=-198,
        z=760,
    )
    coin_cup = s3d.at(
        s3d.material(s3d.box("coin_dispense_cup", 110, 22, 90), *CHROME),
        x=-80,
        y=-208,
        z=840,
    )
    validator = s3d.at(
        s3d.material(s3d.box("bill_validator_bezel", 90, 16, 120), *VALIDATOR),
        x=80,
        y=-208,
        z=1080,
    )
    t_handle = s3d.at(
        s3d.material(s3d.box("t_handle_lock", 64, 18, 22), *CHROME),
        x=120,
        y=-210,
        z=940,
    )
    door_group = s3d.group("changer_door_group", door_slab, coin_cup, validator, t_handle)
    hinge = s3d.joint(
        "changer_service_door",
        door_group,
        on=s3d.bbox(safe_box, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    return s3d.assembly(
        "laundry_coin_changer",
        flange,
        pedestal,
        safe_box,
        header,
        hinge,
    )
