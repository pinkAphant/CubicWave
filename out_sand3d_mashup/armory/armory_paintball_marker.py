"""Stylized arcade tournament paintball marker game prop with hopper pod and HPA bottle."""
import sand3d as s3d

LIME = ("painted_metal", "#7EE026")
MATTE_BLACK = ("plastic", "#1F2329")
STEEL = ("brushed_steel", "#5C6670")
RUBBER = ("rubber", "#181B20")
TANK_BLUE = ("painted_metal", "#2A68B8")
HOPPER_SMOKE = ("glass", "#3A424D")


def build():
    parts = []

    # Bottomline ASA regulator rail seated squarely at z=0
    asa_block = s3d.at(
        s3d.material(s3d.box("pb_asa_regulator", 32, 86, 20), *STEEL),
        y=56,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("pb_grip", 30, 40, 96), *RUBBER),
        y=42,
        z=18,
        rx=-12,
    )
    trigger_guard = s3d.at(
        s3d.material(s3d.box("pb_trigger_guard", 18, 56, 40), *MATTE_BLACK),
        y=-6,
        z=66,
    )
    double_trigger = s3d.at(
        s3d.material(s3d.box("pb_double_trigger", 10, 12, 34), *LIME),
        y=2,
        z=72,
        rx=14,
    )
    parts.extend([asa_block, grip, trigger_guard, double_trigger])

    # Rear HPA air tank threaded into ASA bottle mount
    with s3d.facets(10):
        hpa_neck = s3d.at(
            s3d.material(s3d.cylinder("pb_hpa_neck", 24, 34), *STEEL),
            y=94,
            z=26,
            rx=-90,
        )
        hpa_tank = s3d.at(
            s3d.material(s3d.cylinder("pb_hpa_bottle", 86, 176), *TANK_BLUE),
            y=124,
            z=44,
            rx=-90,
        )
        hpa_butt = s3d.at(
            s3d.material(s3d.cone("pb_hpa_butt", 86, 24, d2=58), *RUBBER),
            y=298,
            z=44,
            rx=-90,
        )
    parts.extend([hpa_neck, hpa_tank, hpa_butt])

    # Slim anodized lime & black marker body + front vertical regulator foregrip
    body_lower = s3d.at(
        s3d.material(s3d.box("pb_body_lower", 34, 186, 28), *MATTE_BLACK),
        y=-26,
        z=108,
    )
    body_upper = s3d.at(
        s3d.material(s3d.box("pb_body_upper", 36, 198, 32), *LIME),
        y=-30,
        z=134,
    )
    with s3d.facets(8):
        front_reg = s3d.at(
            s3d.material(s3d.cylinder("pb_front_regulator", 30, 92), *STEEL),
            y=-104,
            z=22,
        )
        barrel = s3d.at(
            s3d.material(s3d.tube("pb_barrel", 24, 16, 248), *MATTE_BLACK),
            y=-126,
            z=150,
            rx=90,
        )
        barrel_tip = s3d.at(
            s3d.material(s3d.tube("pb_barrel_tip", 28, 16, 62), *LIME),
            y=-330,
            z=150,
            rx=90,
        )
        feedneck = s3d.at(
            s3d.material(s3d.cylinder("pb_feedneck", 28, 44), *LIME),
            y=-74,
            z=164,
        )
    parts.extend([body_lower, body_upper, front_reg, barrel, barrel_tip, feedneck])

    # Bulbous gravity-fed paintball hopper pod + flip-lid on revolute joint
    with s3d.facets(10):
        hopper_body = s3d.at(
            s3d.material(s3d.cone("pb_hopper_body", 76, 118, d2=96), *HOPPER_SMOKE),
            y=-14,
            z=248,
            rx=90,
        )
        hopper_rear = s3d.at(
            s3d.material(s3d.cone("pb_hopper_rear", 76, 46, d2=44), *MATTE_BLACK),
            y=-14,
            z=248,
            rx=-90,
        )
        hopper_nose = s3d.at(
            s3d.material(s3d.cone("pb_hopper_nose", 96, 44, d2=52), *HOPPER_SMOKE),
            y=-130,
            z=248,
            rx=90,
        )
    hopper_lid = s3d.at(
        s3d.material(s3d.box("pb_hopper_lid", 58, 66, 12), *LIME),
        y=-64,
        z=292,
    )
    parts.extend([hopper_body, hopper_rear, hopper_nose])
    parts.append(
        s3d.joint(
            "hopper_lid_hinge",
            hopper_lid,
            on=s3d.bbox(hopper_body, "+Z"),
            kind="revolute",
            axis="+X",
            range=(0, 95),
        )
    )

    return s3d.assembly("armory_paintball_marker", *parts)
