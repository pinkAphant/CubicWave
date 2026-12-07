"""Wall-mounted industrial 3-pipe steel steam and process header manifold."""
import sand3d as s3d

DARK_STEEL = ("painted_metal", "#2A2E34")
PIPE = ("brushed_steel", "#9AA2AA")
BRASS = ("brass", "#D6A84C")
CRIMSON = ("painted_metal", "#CC2824")


def build():
    parts = []

    for bz in (240, 1340):
        strut = s3d.at(
            s3d.material(s3d.box(f"wall_strut_{bz}", 1380, 42, 60), *DARK_STEEL),
            x=0,
            y=169,
            z=bz,
        )
        parts.append(strut)

    with s3d.facets(12):
        header = s3d.at(
            s3d.material(s3d.cylinder("main_header_pipe", 140, 1440), *PIPE),
            x=-720,
            y=70,
            z=70,
            ry=90,
        )
        parts.append(header)

        for rx in (-460, 0, 460):
            riser = s3d.at(
                s3d.material(s3d.cylinder(f"riser_pipe_{rx}", 92, 1610), *PIPE),
                x=rx,
                y=70,
                z=70,
            )
            flange_low = s3d.at(
                s3d.material(s3d.cylinder(f"flange_low_{rx}", 156, 28), *PIPE),
                x=rx,
                y=70,
                z=160,
            )
            flange_high = s3d.at(
                s3d.material(s3d.cylinder(f"flange_high_{rx}", 156, 28), *PIPE),
                x=rx,
                y=70,
                z=1460,
            )
            clamp_arm = s3d.at(
                s3d.material(s3d.box(f"pipe_clamp_{rx}", 118, 95, 50), *DARK_STEEL),
                x=rx,
                y=115,
                z=1344,
            )
            parts.extend([riser, flange_low, flange_high, clamp_arm])

    with s3d.facets(8):
        for rx in (-460, 0, 460):
            gauge_stem = s3d.at(
                s3d.material(s3d.cylinder(f"gauge_stem_{rx}", 20, 64), *BRASS),
                x=rx,
                y=40,
                z=1140,
                rx=90,
            )
            gauge_dial = s3d.at(
                s3d.material(s3d.cylinder(f"gauge_dial_{rx}", 110, 36), *BRASS),
                x=rx,
                y=-10,
                z=1140,
                rx=90,
            )
            valve_stem = s3d.at(
                s3d.material(s3d.cylinder(f"valve_stem_{rx}", 28, 210), *PIPE),
                x=rx,
                y=45,
                z=820,
                rx=90,
            )
            wheel_rim = s3d.at(
                s3d.material(s3d.torus(f"valve_wheel_{rx}", 190, 26), *CRIMSON),
                x=rx,
                y=-164,
                z=820,
                rx=90,
            )
            spoke_v = s3d.at(
                s3d.material(s3d.box(f"valve_spoke_v_{rx}", 20, 20, 185), *CRIMSON),
                x=rx,
                y=-164,
                z=728,
            )
            spoke_h = s3d.at(
                s3d.material(s3d.box(f"valve_spoke_h_{rx}", 185, 20, 20), *CRIMSON),
                x=rx,
                y=-164,
                z=810,
            )
            parts.extend([gauge_stem, gauge_dial, valve_stem, wheel_rim, spoke_v, spoke_h])

    for rx in (-460, 460):
        low_arm = s3d.at(
            s3d.material(s3d.box(f"lower_bracket_{rx}", 118, 95, 50), *DARK_STEEL),
            x=rx,
            y=115,
            z=244,
        )
        parts.append(low_arm)

    return s3d.assembly("ind_pipe_manifold_valves", *parts)
