"""Stylized utility grappling-hook launcher game prop with side cable spool and 4-prong claw."""
import math
import sand3d as s3d

YELLOW = ("painted_metal", "#F0B418")
GUNMETAL = ("steel", "#323840")
CHROME = ("chrome", "#C6D0D8")
RUBBER = ("rubber", "#1E2226")
CABLE = ("steel", "#68737E")
LED = ("light", "#32FF6A")


def build():
    parts = []

    # Pistol grip seated squarely at z=0 + trigger guard
    grip_base = s3d.at(
        s3d.material(s3d.box("grapple_grip_base", 34, 46, 12), *RUBBER),
        y=84,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("grapple_grip", 32, 40, 88), *RUBBER),
        y=78,
        z=10,
        rx=-14,
    )
    guard = s3d.at(
        s3d.material(s3d.box("grapple_trigger_guard", 18, 48, 28), *GUNMETAL),
        y=34,
        z=66,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("grapple_trigger", 8, 12, 20), *YELLOW),
        y=42,
        z=72,
        rx=16,
    )
    parts.extend([grip_base, grip, guard, trigger])

    # Compact tactical yellow & gunmetal motor housing + top battery pack
    housing = s3d.at(
        s3d.material(s3d.box("grapple_housing", 66, 206, 74), *YELLOW),
        y=16,
        z=88,
    )
    rear_cap = s3d.at(
        s3d.material(s3d.box("grapple_rear_cap", 58, 22, 62), *GUNMETAL),
        y=124,
        z=94,
    )
    battery = s3d.at(
        s3d.material(s3d.box("grapple_battery_pack", 48, 108, 28), *GUNMETAL),
        y=34,
        z=162,
    )
    status_led = s3d.at(
        s3d.material(s3d.box("grapple_status_led", 20, 10, 10), *LED),
        y=86,
        z=172,
    )
    parts.extend([housing, rear_cap, battery, status_led])

    # Motorized side cable spool on revolute joint
    spool_arm = s3d.at(
        s3d.material(s3d.box("grapple_spool_arm", 26, 56, 46), *GUNMETAL),
        x=-42,
        y=24,
        z=102,
    )
    with s3d.facets(10):
        spool_drum = s3d.at(
            s3d.material(s3d.cylinder("grapple_cable_drum", 58, 34), *CABLE),
            x=-84,
            y=24,
            z=125,
            ry=90,
        )
        spool_cap = s3d.at(
            s3d.material(s3d.cylinder("grapple_spool_cap", 68, 10), *YELLOW),
            x=-90,
            y=24,
            z=125,
            ry=90,
        )
    spool_group = s3d.group("grapple_spool_group", spool_drum, spool_cap)
    parts.append(spool_arm)
    parts.append(
        s3d.joint(
            "spool_spin",
            spool_group,
            on=s3d.bbox(spool_arm, "-X"),
            kind="revolute",
            axis="-X",
            range=(0, 360),
        )
    )

    # Wide launcher tube + 4-prong grappling claw head seated at the muzzle
    with s3d.facets(10):
        tube = s3d.at(
            s3d.material(s3d.tube("grapple_launcher_tube", 52, 36, 126), *GUNMETAL),
            y=-84,
            z=126,
            rx=90,
        )
        claw_hub = s3d.at(
            s3d.material(s3d.cylinder("grapple_claw_hub", 42, 46), *CHROME),
            y=-202,
            z=126,
            rx=90,
        )
        claw_nose = s3d.at(
            s3d.material(s3d.cone("grapple_claw_nose", 36, 42, d2=8), *CHROME),
            y=-246,
            z=126,
            rx=90,
        )
    parts.extend([tube, claw_hub, claw_nose])

    # 4 folded steel grappling hooks radiating around claw hub
    for idx in range(4):
        ang = idx * (math.pi * 0.5) + math.pi * 0.25
        px = math.cos(ang) * 34.0
        pz = 126.0 + math.sin(ang) * 34.0
        prong = s3d.at(
            s3d.material(s3d.box(f"grapple_prong_{idx + 1}", 14, 72, 14), *CHROME),
            x=px,
            y=-206,
            z=pz - 7.0,
            rz=math.degrees(ang) * 0.15,
        )
        hook_tip = s3d.at(
            s3d.material(s3d.box(f"grapple_hook_tip_{idx + 1}", 14, 16, 22), *YELLOW),
            x=px * 1.18,
            y=-174,
            z=pz - 11.0,
        )
        parts.extend([prong, hook_tip])

    return s3d.assembly("armory_grapple_launcher", *parts)
