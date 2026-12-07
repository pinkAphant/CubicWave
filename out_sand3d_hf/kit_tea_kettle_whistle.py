"""Retro domed stovetop whistling tea kettle with hinged whistle flap."""
import sand3d as s3d

BODY_W = 200
CHROME = ("chrome", "#DDE1E6")
RED_METAL = ("painted_metal", "#D84339")
RUBBER = ("rubber", "#222427")


def build():
    parts = []
    with s3d.facets(12):
        base_ring = s3d.at(
            s3d.material(s3d.cylinder("base_ring", BODY_W, 14), *CHROME),
            z=0,
        )
        kettle_body = s3d.at(
            s3d.material(s3d.cone("kettle_body", 196, 92, d2=144), *RED_METAL),
            z=14,
        )
        kettle_dome = s3d.at(
            s3d.material(s3d.dome("kettle_dome", 144, 38), *RED_METAL),
            z=106,
        )
        lid_rim = s3d.at(
            s3d.material(s3d.cylinder("lid_rim", 94, 10), *CHROME),
            z=140,
        )
        parts.extend([base_ring, kettle_body, kettle_dome, lid_rim])

    with s3d.facets(8):
        lid_stem = s3d.at(
            s3d.material(s3d.cylinder("lid_stem", 18, 12), *CHROME),
            z=150,
        )
        lid_knob = s3d.at(
            s3d.material(s3d.cylinder("lid_knob", 34, 14), *CHROME),
            z=162,
        )
        handle_leg_l = s3d.at(
            s3d.material(s3d.box("handle_leg_l", 18, 18, 108), *RUBBER),
            y=-76, z=106,
        )
        handle_leg_r = s3d.at(
            s3d.material(s3d.box("handle_leg_r", 18, 18, 108), *RUBBER),
            y=76, z=106,
        )
        handle_grip = s3d.at(
            s3d.material(s3d.box("handle_grip", 22, 170, 20), *RUBBER),
            y=0, z=210,
        )
        # Angled tapered spout on +X reaching x=+120 (total X span = -100..+120 = 220 mm)
        spout_raw = s3d.at(
            s3d.material(s3d.cone("kettle_spout", 34, 52, d2=18), *CHROME),
            ry=40,
        )
        spout = s3d.at(spout_raw, x=80, z=66)
        flap_raw = s3d.at(
            s3d.material(s3d.cylinder("whistle_flap", 22, 10), *CHROME),
            ry=40,
        )
        whistle_flap = s3d.at(flap_raw, x=96, z=106)
        parts.extend([
            lid_stem, lid_knob,
            handle_leg_l, handle_leg_r, handle_grip,
            spout, whistle_flap,
        ])

    s3d.joint(
        "whistle_cap_hinge",
        whistle_flap,
        on=s3d.bbox(spout, "+X+Z"),
        kind="revolute",
        axis="Y",
        range=(0, 65),
    )
    return s3d.assembly("kit_tea_kettle_whistle", *parts)
