"""Salvage primer-grey stamped-steel sedan car hood panel with power-bulge ridge."""
import sand3d as s3d

PRIMER = ("painted_metal", "#888E94")
DARK_NOZZLE = ("plastic", "#24282C")


def build():
    parts = []
    # Slightly crowned chamfered primer trapezoid sheet panel (1480 x 1260 x 120 mm)
    hood_prof = s3d.poly([
        (-640, -630),
        (640, -630),
        (740, 630),
        (-740, 630),
    ])
    main_panel = s3d.at(
        s3d.material(s3d.extrude("car_hood_panel", hood_prof, 68), *PRIMER),
        z=0,
    )
    parts.append(main_panel)

    # Bold central raised power-bulge ridge reaching z=120 mm
    bulge = s3d.at(
        s3d.material(s3d.box("car_hood_power_bulge", 440, 960, 52), *PRIMER),
        y=60,
        z=68,
    )
    parts.append(bulge)

    # Twin recessed rear windshield spray nozzle nubs
    for side, sx in [("left", -280), ("right", 280)]:
        nozzle = s3d.at(
            s3d.material(s3d.box(f"hood_washer_nozzle_{side}", 32, 40, 16), *DARK_NOZZLE),
            x=sx,
            y=520,
            z=68,
        )
        parts.append(nozzle)

    return s3d.assembly("garage_spare_car_hood", *parts)
