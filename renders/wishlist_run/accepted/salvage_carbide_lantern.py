"""Vintage brass acetylene carbide miner's lantern with chrome reflector and flame."""
import sand3d as s3d

BRASS = ("brass", "#C49A42")
CHROME = ("chrome", "#CFD6DC")
FLAME = ("light", "#FFF4CC")

WIDTH = 145
DEPTH = 145
HEIGHT = 290


def build():
    parts = []
    with s3d.facets(16):
        # Twin-chamber water/carbide cylinder at z=0..140
        base_tank = s3d.at(
            s3d.material(s3d.cylinder("carbide_water_tank", 118, 140), *BRASS),
            x=0,
            y=0,
            z=0,
        )
        # Flared chrome parabolic reflector at z=140..220
        reflector = s3d.at(
            s3d.material(s3d.cone("chrome_reflector", 118, 80, d2=145), *CHROME),
            x=0,
            y=0,
            z=140,
        )
        # Glowing flame core at z=160..220
        flame = s3d.at(
            s3d.material(s3d.cone("lantern_flame", 48, 60, d2=14), *FLAME),
            x=0,
            y=0,
            z=160,
        )
        # Top brass drip valve cap at z=220..240
        top_cap = s3d.at(
            s3d.material(s3d.cylinder("lantern_top_cap", 118, 20), *BRASS),
            x=0,
            y=0,
            z=220,
        )
        parts.extend([base_tank, reflector, flame, top_cap])

    # Top drip valve lever (z=240..260)
    valve_lever = s3d.at(
        s3d.material(s3d.box("drip_valve_lever", 16, 48, 20), *BRASS),
        x=0,
        y=0,
        z=240,
    )
    # Wire bail handle arching to z=290 (offset in Y so it stays within depth 145)
    bail_l = s3d.at(
        s3d.material(s3d.box("bail_handle_left", 10, 10, 50), *BRASS),
        x=-58,
        y=0,
        z=240,
    )
    bail_r = s3d.at(
        s3d.material(s3d.box("bail_handle_right", 10, 10, 50), *BRASS),
        x=58,
        y=0,
        z=240,
    )
    bail_top = s3d.at(
        s3d.material(s3d.box("bail_handle_top", 126, 10, 10), *BRASS),
        x=0,
        y=0,
        z=280,
    )
    parts.extend([valve_lever, bail_l, bail_r, bail_top])

    return s3d.assembly("salvage_carbide_lantern", *parts)
