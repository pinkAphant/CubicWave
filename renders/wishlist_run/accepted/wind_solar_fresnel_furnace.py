"""Salvaged rear-projection-TV Fresnel solar concentrator frame."""
import sand3d as s3d

STEEL = ("steel", "#4C5056")
GLASS = ("glass", "#D8EEF4")
CONCRETE = ("concrete", "#8D8C87")


def build():
    parts = []
    # Concrete target hearth brick at z=0
    hearth = s3d.at(
        s3d.material(s3d.box("concrete_hearth_brick", 420, 420, 260), *CONCRETE),
        x=0,
        y=-220,
        z=0,
    )
    parts.append(hearth)

    # Pivoting steel floor easel legs (z=0..1520)
    for side, sx in [("left", -480), ("right", 480)]:
        leg_f = s3d.at(
            s3d.material(s3d.box(f"easel_leg_f_{side}", 44, 44, 1520), *STEEL),
            x=sx,
            y=-380,
            z=0,
            rx=-14,
        )
        leg_b = s3d.at(
            s3d.material(s3d.box(f"easel_leg_b_{side}", 44, 44, 1520), *STEEL),
            x=sx,
            y=380,
            z=0,
            rx=14,
        )
        parts.extend([leg_f, leg_b])

    # Crossbar connecting easel legs at top
    crossbar = s3d.at(
        s3d.material(s3d.box("easel_top_crossbar", 1000, 60, 60), *STEEL),
        x=0,
        y=0,
        z=1460,
    )
    parts.append(crossbar)

    # Clear ridged Fresnel lens angled above hearth
    lens_frame = s3d.at(
        s3d.material(s3d.box("fresnel_lens_frame", 920, 30, 920), *STEEL),
        x=0,
        y=-40,
        z=420,
        rx=-22,
    )
    lens_glass = s3d.at(
        s3d.material(s3d.box("fresnel_lens_glass", 860, 16, 860), *GLASS),
        x=0,
        y=-60,
        z=440,
        rx=-22,
    )
    parts.extend([lens_frame, lens_glass])

    return s3d.assembly("wind_solar_fresnel_furnace", *parts)
