"""Weathered timber-clad pirate plank dunk tank with hinged oak seat and brass ship-wheel target."""
import sand3d as s3d

WALNUT = ("walnut", "#5E3C22")
OAK = ("oak", "#8A5E36")
BRASS = ("brass", "#D4A446")
STEEL = ("steel", "#343A40")
WATER = ("water", "#2A8CB8")

WIDTH = 2200
DEPTH = 1600
HEIGHT = 2450


def build():
    parts = []
    # Weathered walnut timber-clad tank basin (2200 x 1200 x 1100 at y=+200)
    basin_outer = s3d.at(
        s3d.material(s3d.box("tank_timber_basin", WIDTH, 1200, 1100), *WALNUT),
        x=0,
        y=200,
        z=0,
    )
    basin_cav = s3d.at(
        s3d.box("tank_basin_cavity", WIDTH - 120, 1200 - 120, 1000),
        x=0,
        y=200,
        z=120,
    )
    tank_basin = s3d.cut(basin_outer, basin_cav)
    parts.append(tank_basin)

    # Water surface inside basin
    water = s3d.at(
        s3d.material(s3d.box("tank_water_surface", WIDTH - 140, 1200 - 140, 760), *WATER),
        x=0,
        y=200,
        z=120,
    )
    parts.append(water)

    # Projecting oak hinged walk-the-plank seat cantilevered over front (-Y)
    plank_seat = s3d.at(
        s3d.material(s3d.box("oak_plank_seat", 480, 680, 60), *OAK),
        x=0,
        y=-620,
        z=1040,
    )
    parts.append(plank_seat)

    # Twin steel support posts + overhead gantry beam (z = 1100..2450)
    for side, sx in [("left", -920), ("right", 920)]:
        post = s3d.at(
            s3d.material(s3d.box(f"gantry_post_{side}", 80, 80, 1350), *STEEL),
            x=sx,
            y=200,
            z=1100,
        )
        parts.append(post)

    gantry_beam = s3d.at(
        s3d.material(s3d.box("gantry_crossbeam", WIDTH, 100, 100), *STEEL),
        x=0,
        y=200,
        z=2350,
    )
    parts.append(gantry_beam)

    # Brass ship-wheel target mounted on center post
    with s3d.facets(12):
        wheel_rim = s3d.at(
            s3d.material(s3d.torus("brass_ship_wheel_rim", 420, 44), *BRASS),
            x=0,
            y=200,
            z=1780,
            rx=90,
        )
        wheel_hub = s3d.at(
            s3d.material(s3d.cylinder("brass_ship_wheel_hub", 120, 80), *BRASS),
            x=0,
            y=240,
            z=1780,
            rx=90,
        )
        parts.extend([wheel_rim, wheel_hub])

    return s3d.assembly("ev_dunk_tank_pirate_plank_tank", *parts)
