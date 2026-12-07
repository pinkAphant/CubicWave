"""Stylized low-poly pump-action shotgun game prop with sliding forend."""
import sand3d as s3d

WALNUT = ("walnut", "#7A4B2A")
STEEL = ("steel", "#353B42")
GUNMETAL = ("brushed_steel", "#5A626B")
RUBBER = ("rubber", "#1E2125")
BRASS = ("brass", "#D4A64A")


def build():
    parts = []

    # Rubber buttpad + walnut buttstock seated squarely at z=0
    buttpad = s3d.at(
        s3d.material(s3d.box("shotgun_buttpad", 42, 22, 118), *RUBBER),
        y=340,
        z=0,
    )
    stock_rear = s3d.at(
        s3d.material(s3d.box("shotgun_stock_rear", 40, 170, 96), *WALNUT),
        y=248,
        z=14,
        rx=6,
    )
    stock_wrist = s3d.at(
        s3d.material(s3d.box("shotgun_stock_wrist", 36, 90, 48), *WALNUT),
        y=130,
        z=78,
        rx=12,
    )
    parts.extend([buttpad, stock_rear, stock_wrist])

    # Boxy steel receiver + ejection port + top optic rail strip
    receiver = s3d.at(
        s3d.material(s3d.box("shotgun_receiver", 42, 188, 66), *STEEL),
        y=0,
        z=96,
    )
    eject_plate = s3d.at(
        s3d.material(s3d.box("shotgun_bolt_plate", 6, 62, 24), *GUNMETAL),
        x=-21,
        y=-22,
        z=120,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("shotgun_top_rail", 22, 152, 10), *GUNMETAL),
        y=-4,
        z=162,
    )
    parts.extend([receiver, eject_plate, top_rail])

    # Trigger guard & trigger
    guard = s3d.at(
        s3d.material(s3d.box("shotgun_trigger_guard", 16, 52, 28), *STEEL),
        y=46,
        z=70,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("shotgun_trigger", 8, 10, 20), *BRASS),
        y=52,
        z=76,
        rx=14,
    )
    parts.extend([guard, trigger])

    # Upper barrel + lower magazine tube + front clamp + brass bead sight
    with s3d.facets(8):
        barrel = s3d.at(
            s3d.material(s3d.tube("shotgun_barrel", 26, 18, 410), *STEEL),
            y=-90,
            z=144,
            rx=90,
        )
        mag_tube = s3d.at(
            s3d.material(s3d.cylinder("shotgun_mag_tube", 24, 360), *GUNMETAL),
            y=-90,
            z=114,
            rx=90,
        )
        front_bead = s3d.at(
            s3d.material(s3d.sphere("shotgun_front_bead", 8), *BRASS),
            y=-490,
            z=159,
        )
    clamp = s3d.at(
        s3d.material(s3d.box("shotgun_barrel_clamp", 30, 24, 54), *STEEL),
        y=-420,
        z=102,
    )
    parts.extend([barrel, mag_tube, front_bead, clamp])

    # Ribbed walnut pump forend on prismatic joint along barrel axis
    with s3d.facets(8):
        pump_body = s3d.at(
            s3d.material(s3d.cylinder("shotgun_pump_body", 44, 168), *WALNUT),
            y=-196,
            z=114,
            rx=90,
        )
    pump_rib_1 = s3d.at(
        s3d.material(s3d.box("shotgun_pump_rib_1", 46, 16, 42), *WALNUT),
        y=-236,
        z=93,
    )
    pump_rib_2 = s3d.at(
        s3d.material(s3d.box("shotgun_pump_rib_2", 46, 16, 42), *WALNUT),
        y=-280,
        z=93,
    )
    pump_rib_3 = s3d.at(
        s3d.material(s3d.box("shotgun_pump_rib_3", 46, 16, 42), *WALNUT),
        y=-324,
        z=93,
    )
    pump_group = s3d.group(
        "shotgun_pump_group",
        pump_body,
        pump_rib_1,
        pump_rib_2,
        pump_rib_3,
    )
    parts.append(
        s3d.joint(
            "pump_slide",
            pump_group,
            on=s3d.bbox(receiver, "-Y"),
            kind="prismatic",
            axis="+Y",
            range=(0, 95),
        )
    )

    return s3d.assembly("armory_shotgun", *parts)
