"""Stylized low-poly shoulder-fired rocket launcher game prop with sliding warhead."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C5C3D")
WALNUT = ("walnut", "#7A4C2B")
STEEL = ("steel", "#343A40")
GUNMETAL = ("brushed_steel", "#5C656E")
WARHEAD = ("painted_metal", "#5E6B42")
STRIPE = ("painted_metal", "#E6B422")


def build():
    parts = []

    # Twin pistol grips seated squarely at z=0
    grip_primary_base = s3d.at(
        s3d.material(s3d.box("rpg_grip_primary_base", 30, 42, 10), *WALNUT),
        y=-36,
        z=0,
    )
    grip_primary = s3d.at(
        s3d.material(s3d.box("rpg_grip_primary", 28, 38, 92), *WALNUT),
        y=-40,
        z=8,
        rx=-12,
    )
    grip_front_base = s3d.at(
        s3d.material(s3d.box("rpg_grip_front_base", 30, 40, 10), *WALNUT),
        y=-196,
        z=0,
    )
    grip_front = s3d.at(
        s3d.material(s3d.box("rpg_grip_front", 28, 36, 92), *WALNUT),
        y=-196,
        z=8,
        rx=8,
    )
    parts.extend([grip_primary_base, grip_primary, grip_front_base, grip_front])

    # Trigger guard + receiver saddle connecting grips to launch tube
    guard = s3d.at(
        s3d.material(s3d.box("rpg_trigger_guard", 18, 48, 28), *STEEL),
        y=-78,
        z=68,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("rpg_trigger", 8, 10, 20), *STRIPE),
        y=-70,
        z=74,
        rx=14,
    )
    saddle = s3d.at(
        s3d.material(s3d.box("rpg_grip_saddle", 42, 210, 28), *STEEL),
        y=-116,
        z=92,
    )
    parts.extend([guard, trigger, saddle])

    # Main launch tube + walnut heat-shield wrap + flared rear venturi exhaust cone
    with s3d.facets(10):
        tube_main = s3d.at(
            s3d.material(s3d.tube("rpg_launch_tube", 52, 42, 760), *OLIVE),
            y=340,
            z=140,
            rx=90,
        )
        heat_shield = s3d.at(
            s3d.material(s3d.cylinder("rpg_heat_shield", 68, 290), *WALNUT),
            y=230,
            z=140,
            rx=90,
        )
        venturi_neck = s3d.at(
            s3d.material(s3d.cone("rpg_venturi_cone", 52, 118, d2=96), *STEEL),
            y=340,
            z=140,
            rx=-90,
        )
        muzzle_collar = s3d.at(
            s3d.material(s3d.cylinder("rpg_muzzle_collar", 66, 36), *GUNMETAL),
            y=-390,
            z=140,
            rx=90,
        )
    parts.extend([tube_main, heat_shield, venturi_neck, muzzle_collar])

    # Folding iron ladder sights on top of tube
    rear_sight = s3d.at(
        s3d.material(s3d.box("rpg_rear_sight", 28, 12, 46), *STEEL),
        y=-46,
        z=166,
    )
    front_sight = s3d.at(
        s3d.material(s3d.box("rpg_front_sight", 28, 12, 52), *STEEL),
        y=-368,
        z=166,
    )
    parts.extend([rear_sight, front_sight])

    # Oversized stylized warhead assembly seated in muzzle on prismatic joint
    with s3d.facets(8):
        wh_stem = s3d.at(
            s3d.material(s3d.cylinder("rpg_warhead_stem", 38, 110), *GUNMETAL),
            y=-380,
            z=140,
            rx=90,
        )
        wh_tail = s3d.at(
            s3d.material(s3d.cone("rpg_warhead_tail", 38, 72, d2=92), *WARHEAD),
            y=-440,
            z=140,
            rx=90,
        )
        wh_band = s3d.at(
            s3d.material(s3d.cylinder("rpg_warhead_band", 94, 24), *STRIPE),
            y=-510,
            z=140,
            rx=90,
        )
        wh_nose = s3d.at(
            s3d.material(s3d.cone("rpg_warhead_nose", 92, 128, d2=18), *WARHEAD),
            y=-532,
            z=140,
            rx=90,
        )
        wh_tip = s3d.at(
            s3d.material(s3d.cylinder("rpg_warhead_tip", 18, 28), *GUNMETAL),
            y=-658,
            z=140,
            rx=90,
        )
    warhead_group = s3d.group("rpg_warhead_group", wh_stem, wh_tail, wh_band, wh_nose, wh_tip)
    parts.append(
        s3d.joint(
            "warhead_slide",
            warhead_group,
            on=s3d.bbox(muzzle_collar, "-Y"),
            kind="prismatic",
            axis="-Y",
            range=(0, 160),
        )
    )

    return s3d.assembly("armory_rpg", *parts)
