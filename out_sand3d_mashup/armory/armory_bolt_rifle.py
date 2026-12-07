"""Stylized low-poly bolt-action marksman rifle game prop with tubular scope and bolt handle."""
import sand3d as s3d

WALNUT = ("walnut", "#6B4226")
STEEL = ("steel", "#2F353C")
GUNMETAL = ("brushed_steel", "#5D6670")
RUBBER = ("rubber", "#1C1F24")
LENS = ("glass", "#48C9E8")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []

    # Rubber buttpad + walnut rifle stock seated squarely at z=0
    buttpad = s3d.at(
        s3d.material(s3d.box("rifle_buttpad", 42, 20, 114), *RUBBER),
        y=380,
        z=0,
    )
    stock_body = s3d.at(
        s3d.material(s3d.box("rifle_stock_butt", 40, 210, 88), *WALNUT),
        y=268,
        z=18,
        rx=4,
    )
    cheek_comb = s3d.at(
        s3d.material(s3d.box("rifle_cheek_comb", 36, 130, 26), *WALNUT),
        y=276,
        z=102,
    )
    stock_grip = s3d.at(
        s3d.material(s3d.box("rifle_stock_grip", 36, 86, 52), *WALNUT),
        y=130,
        z=74,
        rx=12,
    )
    stock_chassis = s3d.at(
        s3d.material(s3d.box("rifle_stock_chassis", 42, 340, 46), *WALNUT),
        y=-68,
        z=88,
    )
    stock_forend = s3d.at(
        s3d.material(s3d.box("rifle_stock_forend", 34, 190, 34), *WALNUT),
        y=-290,
        z=96,
    )
    parts.extend([buttpad, stock_body, cheek_comb, stock_grip, stock_chassis, stock_forend])

    # Box magazine + trigger guard
    mag = s3d.at(
        s3d.material(s3d.box("rifle_box_mag", 26, 68, 42), *STEEL),
        y=-26,
        z=54,
    )
    guard = s3d.at(
        s3d.material(s3d.box("rifle_trigger_guard", 16, 48, 26), *STEEL),
        y=56,
        z=66,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("rifle_trigger", 8, 10, 18), *BRASS),
        y=60,
        z=72,
        rx=14,
    )
    parts.extend([mag, guard, trigger])

    # Cylindrical steel receiver + long free-float barrel + muzzle brake
    with s3d.facets(8):
        receiver = s3d.at(
            s3d.material(s3d.cylinder("rifle_receiver", 34, 192), *STEEL),
            y=86,
            z=132,
            rx=90,
        )
        barrel = s3d.at(
            s3d.material(s3d.tube("rifle_barrel", 22, 10, 520), *STEEL),
            y=-104,
            z=134,
            rx=90,
        )
        muzzle_brake = s3d.at(
            s3d.material(s3d.tube("rifle_muzzle_brake", 28, 12, 54), *GUNMETAL),
            y=-620,
            z=134,
            rx=90,
        )
    parts.extend([receiver, barrel, muzzle_brake])

    # Top scope rail + dual scope rings + low-poly tubular optic scope
    rail = s3d.at(
        s3d.material(s3d.box("rifle_scope_rail", 22, 160, 10), *GUNMETAL),
        y=-10,
        z=146,
    )
    ring_rear = s3d.at(
        s3d.material(s3d.box("rifle_scope_ring_rear", 28, 16, 26), *STEEL),
        y=34,
        z=154,
    )
    ring_front = s3d.at(
        s3d.material(s3d.box("rifle_scope_ring_front", 28, 16, 26), *STEEL),
        y=-56,
        z=154,
    )
    with s3d.facets(8):
        scope_tube = s3d.at(
            s3d.material(s3d.cylinder("rifle_scope_tube", 26, 172), *STEEL),
            y=76,
            z=180,
            rx=90,
        )
        scope_obj = s3d.at(
            s3d.material(s3d.cone("rifle_scope_objective", 26, 72, d2=44), *STEEL),
            y=-94,
            z=180,
            rx=90,
        )
        scope_eye = s3d.at(
            s3d.material(s3d.cylinder("rifle_scope_eyepiece", 36, 42), *STEEL),
            y=114,
            z=180,
            rx=90,
        )
        scope_lens = s3d.at(
            s3d.material(s3d.cylinder("rifle_scope_lens", 38, 6), *LENS),
            y=-164,
            z=180,
            rx=90,
        )
        turret_top = s3d.at(
            s3d.material(s3d.cylinder("rifle_scope_turret", 14, 16), *GUNMETAL),
            y=-10,
            z=190,
        )
    parts.extend([rail, ring_rear, ring_front, scope_tube, scope_obj, scope_eye, scope_lens, turret_top])

    # Bolt handle + turned spherical bolt knob on prismatic joint
    with s3d.facets(8):
        bolt_body = s3d.at(
            s3d.material(s3d.cylinder("rifle_bolt_body", 18, 118), *GUNMETAL),
            y=74,
            z=132,
            rx=90,
        )
        bolt_stem = s3d.at(
            s3d.material(s3d.cylinder("rifle_bolt_stem", 8, 34), *GUNMETAL),
            x=-12,
            y=46,
            z=128,
            ry=-90,
        )
        bolt_knob = s3d.at(
            s3d.material(s3d.sphere("rifle_bolt_knob", 18), *BRASS),
            x=-48,
            y=46,
            z=128,
        )
    bolt_group = s3d.group("rifle_bolt_group", bolt_body, bolt_stem, bolt_knob)
    parts.append(
        s3d.joint(
            "bolt_slide",
            bolt_group,
            on=s3d.bbox(receiver, "+Y"),
            kind="prismatic",
            axis="+Y",
            range=(0, 78),
        )
    )

    return s3d.assembly("armory_bolt_rifle", *parts)
