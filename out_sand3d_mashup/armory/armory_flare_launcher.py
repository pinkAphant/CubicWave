"""Stylized low-poly break-action safety flare launcher game prop."""
import sand3d as s3d

ORANGE = ("plastic", "#F26419")
DARK_POLY = ("plastic", "#24282E")
STEEL = ("steel", "#3A4048")
BRASS = ("brass", "#D6A73E")
WHITE = ("plastic", "#E9EEF2")


def build():
    parts = []

    # Chunky safety-orange grip seated squarely at z=0
    grip_base = s3d.at(
        s3d.material(s3d.box("flare_grip_base", 36, 48, 12), *DARK_POLY),
        y=62,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("flare_grip", 34, 44, 90), *ORANGE),
        y=56,
        z=10,
        rx=-16,
    )
    parts.extend([grip_base, grip])

    # Compact receiver frame + trigger guard + chunky hammer spur
    frame = s3d.at(
        s3d.material(s3d.box("flare_frame", 38, 108, 56), *ORANGE),
        y=8,
        z=86,
    )
    guard = s3d.at(
        s3d.material(s3d.box("flare_trigger_guard", 20, 52, 30), *DARK_POLY),
        y=8,
        z=62,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("flare_trigger", 10, 12, 22), *STEEL),
        y=16,
        z=68,
        rx=16,
    )
    hammer = s3d.at(
        s3d.material(s3d.box("flare_hammer", 14, 22, 28), *STEEL),
        y=58,
        z=128,
        rx=-26,
    )
    breech_latch = s3d.at(
        s3d.material(s3d.box("flare_breech_latch", 22, 22, 14), *BRASS),
        y=22,
        z=142,
    )
    hinge_lug = s3d.at(
        s3d.material(s3d.box("flare_hinge_lug", 36, 26, 28), *STEEL),
        y=-42,
        z=86,
    )
    parts.extend([frame, guard, trigger, hammer, breech_latch, hinge_lug])

    # Oversized wide-bore break-action flare barrel + flared bell muzzle on revolute joint
    with s3d.facets(10):
        barrel = s3d.at(
            s3d.material(s3d.tube("flare_barrel", 50, 36, 152), *ORANGE),
            y=-16,
            z=132,
            rx=90,
        )
        breech_ring = s3d.at(
            s3d.material(s3d.cylinder("flare_breech_ring", 54, 20), *BRASS),
            y=-14,
            z=132,
            rx=90,
        )
        muzzle_bell = s3d.at(
            s3d.material(s3d.cone("flare_muzzle_bell", 50, 26, d2=60), *DARK_POLY),
            y=-164,
            z=132,
            rx=90,
        )
    front_sight = s3d.at(
        s3d.material(s3d.wedge("flare_front_sight", 10, 22, 18), *WHITE),
        y=-156,
        z=156,
        rz=180,
    )
    barrel_group = s3d.group(
        "flare_barrel_group",
        barrel,
        breech_ring,
        muzzle_bell,
        front_sight,
    )
    parts.append(
        s3d.joint(
            "break_hinge",
            barrel_group,
            on=s3d.bbox(hinge_lug, "-Y"),
            kind="revolute",
            axis="+X",
            range=(0, 58),
        )
    )

    return s3d.assembly("armory_flare_launcher", *parts)
