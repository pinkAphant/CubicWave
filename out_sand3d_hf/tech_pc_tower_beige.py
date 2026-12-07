"""Classic late-90s beige ATX mid-tower desktop PC case."""
import sand3d as s3d

METAL = ("painted_metal", "#DDD7C5")
BEZEL = ("plastic", "#D3CCB8")
DARK = ("plastic", "#3A3D42")
RUBBER = ("rubber", "#23262A")
GREEN = ("light", "#3BE06A")
AMBER = ("light", "#F5A623")


def build():
    parts = []
    for ix, fx in enumerate((-82, 82)):
        for iy, fy in enumerate((-190, 190)):
            foot = s3d.at(
                s3d.material(s3d.box(f"rubber_foot_{ix}_{iy}", 26, 26, 14), *RUBBER),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

    chassis = s3d.at(
        s3d.material(s3d.box("atx_tower_chassis", 210, 420, 426), *METAL),
        x=0,
        y=15,
        z=14,
    )
    bezel = s3d.at(
        s3d.material(s3d.box("sculpted_front_bezel", 210, 34, 426), *BEZEL),
        x=0,
        y=-213,
        z=14,
    )
    intake_vent = s3d.at(
        s3d.material(s3d.box("lower_intake_grille", 160, 12, 96), *DARK),
        x=0,
        y=-226,
        z=34,
    )
    floppy_bay = s3d.at(
        s3d.material(s3d.box("floppy_bay_slot", 104, 12, 26), *DARK),
        x=0,
        y=-226,
        z=292,
    )
    pwr_btn = s3d.at(
        s3d.material(s3d.box("power_button", 24, 14, 24), *BEZEL),
        x=-34,
        y=-228,
        z=220,
    )
    turbo_btn = s3d.at(
        s3d.material(s3d.box("turbo_button", 18, 14, 18), *BEZEL),
        x=14,
        y=-228,
        z=222,
    )
    green_led = s3d.at(
        s3d.material(s3d.box("power_green_led", 10, 12, 10), *GREEN),
        x=-64,
        y=-226,
        z=226,
    )
    amber_led = s3d.at(
        s3d.material(s3d.box("turbo_amber_led", 10, 12, 10), *AMBER),
        x=44,
        y=-226,
        z=226,
    )
    parts.extend([chassis, bezel, intake_vent, floppy_bay, pwr_btn, turbo_btn, green_led, amber_led])

    cd_tray = s3d.at(
        s3d.material(s3d.box("optical_cd_tray", 148, 120, 14), *BEZEL),
        x=0,
        y=-174,
        z=362,
    )
    tray_joint = s3d.joint(
        "optical_tray_slide",
        cd_tray,
        on=s3d.bbox(bezel, "-Y+Z"),
        kind="prismatic",
        axis="Y",
        range=(-120, 0),
    )

    return s3d.assembly("tech_pc_tower_beige", *parts, tray_joint)
