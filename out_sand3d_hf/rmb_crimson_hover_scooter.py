"""Retro-futuristic crimson rambutan hover-scooter with chrome thrusters, leather saddle, and glowing hover skids."""
import sand3d as s3d

CRIMSON = ("glossy_plastic", "#C21B3A")
CHROME = ("chrome", "#D8DCE2")
LEATHER = ("leather", "#4E2E1C")
RUBBER = ("rubber", "#222428")
LIME_GLOW = ("light", "#7DFF6B")


def build():
    parts = []
    # Twin glowing hover skids seated at z=0
    for side, sx in [("left", -120), ("right", 120)]:
        skid = s3d.at(
            s3d.material(s3d.box(f"hover_skid_{side}", 56, 760, 28), *LIME_GLOW),
            x=sx,
            y=0,
            z=0,
        )
        strut = s3d.at(
            s3d.material(s3d.box(f"skid_strut_{side}", 36, 180, 90), *CHROME),
            x=sx,
            y=0,
            z=28,
        )
        parts.extend([skid, strut])

    # Main crimson hull body
    hull = s3d.at(
        s3d.material(s3d.box("scooter_hull", 320, 880, 140), *CRIMSON),
        x=0,
        y=0,
        z=118,
    )
    parts.append(hull)

    # Leather saddle on rear half
    saddle = s3d.at(
        s3d.material(s3d.box("leather_saddle", 200, 320, 64), *LEATHER),
        x=0,
        y=180,
        z=258,
    )
    parts.append(saddle)

    # Front steering column, fairing, and handlebars
    with s3d.facets(12):
        stem = s3d.at(
            s3d.material(s3d.cylinder("steering_stem", 48, 360), *CHROME),
            x=0,
            y=-300,
            z=258,
        )
        headlight = s3d.at(
            s3d.material(s3d.sphere("front_headlight", 90), *LIME_GLOW),
            x=0,
            y=-440,
            z=210,
        )
        hbar = s3d.at(
            s3d.material(s3d.box("handlebar_cross", 460, 32, 32), *CHROME),
            x=0,
            y=-300,
            z=618,
        )
        grip_l = s3d.at(
            s3d.material(s3d.box("handle_grip_l", 90, 40, 40), *RUBBER),
            x=-230,
            y=-300,
            z=614,
        )
        grip_r = s3d.at(
            s3d.material(s3d.box("handle_grip_r", 90, 40, 40), *RUBBER),
            x=230,
            y=-300,
            z=614,
        )
        parts.extend([stem, headlight, hbar, grip_l, grip_r])

        # Rear twin thruster pods with spiky rambutan fins
        for side, tx in [("left", -120), ("right", 120)]:
            pylon = s3d.at(
                s3d.material(s3d.box(f"thruster_pylon_{side}", 44, 60, 44), *CHROME),
                x=tx,
                y=450,
                z=148,
            )
            pod = s3d.at(
                s3d.material(s3d.cylinder(f"thruster_pod_{side}", 96, 220), *CHROME),
                x=tx,
                y=560,
                z=148,
                rx=90,
            )
            fin = s3d.at(
                s3d.material(s3d.cone(f"thruster_spike_{side}", 40, 80, d2=12), *CRIMSON),
                x=tx,
                y=460,
                z=244,
            )
            parts.extend([pylon, pod, fin])

    return s3d.assembly("rmb_crimson_hover_scooter", *parts)
