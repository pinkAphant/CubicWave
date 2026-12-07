"""Stylized low-poly compact SMG game prop with extended stick mag and bolt slide."""
import sand3d as s3d

DARK_METAL = ("steel", "#2B3038")
GUNMETAL = ("brushed_steel", "#525B66")
POLYMER = ("plastic", "#23262B")
RUBBER = ("rubber", "#1B1E22")
ACCENT = ("painted_metal", "#E59A24")


def build():
    parts = []

    # Extended stick magazine seated squarely at z=0
    mag_floor = s3d.at(
        s3d.material(s3d.box("smg_mag_floorplate", 30, 42, 10), *RUBBER),
        y=-68,
        z=0,
    )
    mag_body = s3d.at(
        s3d.material(s3d.box("smg_stick_mag", 26, 36, 134), *DARK_METAL),
        y=-64,
        z=8,
        rx=6,
    )
    parts.extend([mag_floor, mag_body])

    # Pistol grip + trigger guard
    grip = s3d.at(
        s3d.material(s3d.box("smg_pistol_grip", 30, 40, 94), *POLYMER),
        y=38,
        z=42,
        rx=-14,
    )
    guard = s3d.at(
        s3d.material(s3d.box("smg_trigger_guard", 18, 48, 28), *POLYMER),
        y=-4,
        z=102,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("smg_trigger", 8, 10, 20), *ACCENT),
        y=4,
        z=108,
        rx=16,
    )
    parts.extend([grip, guard, trigger])

    # Blocky stamped lower + upper receiver
    lower_rec = s3d.at(
        s3d.material(s3d.box("smg_lower_receiver", 40, 176, 34), *POLYMER),
        y=-22,
        z=128,
    )
    magwell = s3d.at(
        s3d.material(s3d.box("smg_magwell", 36, 48, 30), *POLYMER),
        y=-62,
        z=110,
    )
    upper_rec = s3d.at(
        s3d.material(s3d.box("smg_upper_receiver", 44, 232, 42), *DARK_METAL),
        y=-46,
        z=158,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("smg_top_rail", 22, 188, 10), *GUNMETAL),
        y=-42,
        z=199,
    )
    rear_sight = s3d.at(
        s3d.material(s3d.box("smg_rear_sight", 22, 16, 16), *GUNMETAL),
        y=56,
        z=204,
    )
    front_sight = s3d.at(
        s3d.material(s3d.box("smg_front_sight", 20, 16, 20), *ACCENT),
        y=-148,
        z=204,
    )
    parts.extend([lower_rec, magwell, upper_rec, top_rail, rear_sight, front_sight])

    # Vented forend shroud + compact suppressor-style muzzle barrel
    forend = s3d.at(
        s3d.material(s3d.box("smg_forend", 42, 108, 42), *POLYMER),
        y=-206,
        z=154,
    )
    under_rail = s3d.at(
        s3d.material(s3d.box("smg_under_rail", 22, 86, 8), *GUNMETAL),
        y=-204,
        z=148,
    )
    with s3d.facets(8):
        barrel = s3d.at(
            s3d.material(s3d.tube("smg_barrel", 24, 12, 92), *GUNMETAL),
            y=-256,
            z=176,
            rx=90,
        )
    parts.extend([forend, under_rail, barrel])

    # Collapsible wire stock struts + rubber buttplate
    for side, sx in (("l", -18), ("r", 18)):
        strut = s3d.at(
            s3d.material(s3d.box(f"smg_stock_strut_{side}", 6, 152, 10), *GUNMETAL),
            x=sx,
            y=138,
            z=166,
        )
        parts.append(strut)
    buttplate = s3d.at(
        s3d.material(s3d.box("smg_stock_buttplate", 42, 18, 92), *RUBBER),
        y=214,
        z=116,
    )
    parts.append(buttplate)

    # Side charging handle + bolt block on prismatic joint
    bolt_block = s3d.at(
        s3d.material(s3d.box("smg_bolt_block", 10, 56, 20), *GUNMETAL),
        x=-22,
        y=-72,
        z=172,
    )
    charge_knob = s3d.at(
        s3d.material(s3d.box("smg_charging_knob", 18, 14, 14), *ACCENT),
        x=26,
        y=-124,
        z=178,
    )
    bolt_group = s3d.group("smg_bolt_group", bolt_block, charge_knob)
    parts.append(
        s3d.joint(
            "bolt_slide",
            bolt_group,
            on=s3d.bbox(upper_rec, "+Z"),
            kind="prismatic",
            axis="+Y",
            range=(0, 62),
        )
    )

    return s3d.assembly("armory_smg", *parts)
