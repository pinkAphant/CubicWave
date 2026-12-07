"""Stylized retro sci-fi atomic plasma blaster game prop with glowing energy core."""
import sand3d as s3d

TEAL = ("painted_metal", "#25878C")
CHROME = ("chrome", "#CFD8E0")
BRASS = ("brass", "#D9A438")
DARK_GRIP = ("rubber", "#22262C")
PLASMA = ("light", "#2BF2FF")
GLASS = ("glass", "#9AF7FF")


def build():
    parts = []

    # Swept retro pistol grip seated squarely at z=0
    grip_foot = s3d.at(
        s3d.material(s3d.box("plasma_grip_foot", 34, 48, 12), *CHROME),
        y=82,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("plasma_grip", 30, 40, 86), *DARK_GRIP),
        y=76,
        z=10,
        rx=-18,
    )
    guard = s3d.at(
        s3d.material(s3d.box("plasma_trigger_guard", 16, 48, 26), *CHROME),
        y=24,
        z=66,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("plasma_trigger", 8, 10, 20), *BRASS),
        y=30,
        z=72,
        rx=18,
    )
    parts.extend([grip_foot, grip, guard, trigger])

    # Streamlined teal atomic chassis + rear chrome dome cap
    chassis = s3d.at(
        s3d.material(s3d.box("plasma_chassis", 52, 164, 56), *TEAL),
        y=22,
        z=88,
    )
    with s3d.facets(10):
        rear_cap = s3d.at(
            s3d.material(s3d.cone("plasma_rear_cap", 54, 42, d2=26), *CHROME),
            y=102,
            z=116,
            rx=-90,
        )
        core_tube = s3d.at(
            s3d.material(s3d.cylinder("plasma_energy_core", 34, 112), *PLASMA),
            y=46,
            z=136,
            rx=90,
        )
        core_glass = s3d.at(
            s3d.material(s3d.tube("plasma_core_sleeve", 42, 36, 104), *GLASS),
            y=42,
            z=136,
            rx=90,
        )
    parts.extend([chassis, rear_cap, core_tube, core_glass])

    # Tapered ray-barrel + 3 brass accelerator rings + flared emitter dish
    with s3d.facets(10):
        barrel = s3d.at(
            s3d.material(s3d.cone("plasma_barrel_cone", 42, 178, d2=18), *CHROME),
            y=-58,
            z=118,
            rx=90,
        )
        for idx, (ry_pos, rd) in enumerate(((-96, 58), (-142, 48), (-188, 38)), 1):
            ring = s3d.at(
                s3d.material(s3d.cylinder(f"plasma_accel_ring_{idx}", rd, 14), *BRASS),
                y=ry_pos,
                z=118,
                rx=90,
            )
            parts.append(ring)
        emitter_dish = s3d.at(
            s3d.material(s3d.cone("plasma_emitter_dish", 18, 22, d2=44), *BRASS),
            y=-232,
            z=118,
            rx=90,
        )
        emitter_tip = s3d.at(
            s3d.material(s3d.sphere("plasma_emitter_orb", 16), *PLASMA),
            y=-256,
            z=118,
        )
    parts.extend([barrel, emitter_dish, emitter_tip])

    # Twin side radiator fins + sliding dorsal heat-vent cowl on prismatic joint
    for side, sx in (("l", -30), ("r", 30)):
        fin = s3d.at(
            s3d.material(s3d.box(f"plasma_side_fin_{side}", 8, 128, 16), *CHROME),
            x=sx,
            y=16,
            z=110,
        )
        parts.append(fin)

    cowl_body = s3d.at(
        s3d.material(s3d.box("plasma_vent_cowl", 46, 94, 18), *TEAL),
        y=6,
        z=156,
    )
    dorsal_fin = s3d.at(
        s3d.material(s3d.wedge("plasma_dorsal_fin", 8, 76, 26), *BRASS),
        y=16,
        z=172,
    )
    vent_group = s3d.group("plasma_vent_group", cowl_body, dorsal_fin)
    parts.append(
        s3d.joint(
            "vent_slide",
            vent_group,
            on=s3d.bbox(chassis, "+Z"),
            kind="prismatic",
            axis="+Y",
            range=(0, 36),
        )
    )

    return s3d.assembly("armory_plasma_blaster", *parts)
