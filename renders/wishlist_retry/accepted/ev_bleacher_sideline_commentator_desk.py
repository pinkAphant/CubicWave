"""Stylized low-poly press-box broadcast desk with acoustic wings, headset stands, and monitor riser."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3A22")
STEEL = ("brushed_steel", "#9AA2AA")
FABRIC = ("fabric", "#24282E")
SCREEN = ("light", "#48D8FF")
HEADSET = ("plastic", "#1E2024")

WIDTH = 1950
DEPTH = 880
HEIGHT = 1080


def build():
    parts = []
    # Press-box walnut desk body (1720 x 620 x 760 at z=0..760)
    desk_body = s3d.at(
        s3d.material(s3d.box("press_box_desk_body", 1720, 620, 760), *WALNUT),
        y=80,
        z=0,
    )
    desk_top = s3d.at(
        s3d.material(s3d.box("press_box_desk_top", WIDTH, DEPTH, 40), *WALNUT),
        y=0,
        z=760,
    )
    parts.extend([desk_body, desk_top])

    # Acoustic side wings (z=800..1080)
    for side, wx in [("left", -890), ("right", 890)]:
        wing = s3d.at(
            s3d.material(s3d.box(f"acoustic_wing_{side}", 170, 620, 280), *FABRIC),
            x=wx,
            y=80,
            z=800,
        )
        parts.append(wing)

    # 2 headset stands on desk_top (z=800..980)
    with s3d.facets(8):
        for side, hx in [("left", -560), ("right", 560)]:
            stand_base = s3d.at(
                s3d.material(s3d.cylinder(f"headset_stand_base_{side}", 110, 24), *STEEL),
                x=hx,
                y=140,
                z=800,
            )
            stand_post = s3d.at(
                s3d.material(s3d.cylinder(f"headset_stand_post_{side}", 24, 156), *STEEL),
                x=hx,
                y=140,
                z=824,
            )
            headset = s3d.at(
                s3d.material(s3d.box(f"headset_crown_{side}", 140, 44, 36), *HEADSET),
                x=hx,
                y=140,
                z=950,
            )
            parts.extend([stand_base, stand_post, headset])

    # Center monitor riser + glowing screen (z=800..1040)
    riser = s3d.at(
        s3d.material(s3d.box("monitor_riser_base", 420, 180, 40), *STEEL),
        y=180,
        z=800,
    )
    monitor = s3d.at(
        s3d.material(s3d.box("broadcast_monitor_screen", 420, 44, 200), *SCREEN),
        y=180,
        z=840,
    )
    parts.extend([riser, monitor])

    return s3d.assembly("ev_bleacher_sideline_commentator_desk", *parts)
