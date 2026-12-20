"""Vintage brass acetylene carbide miner's lantern with chrome reflector."""
import sand3d as s3d

BRASS = ("brass", "#C49A42")
CHROME = ("chrome", "#CFD6DC")
FLAME = ("light", "#FFF4CC")

W, D, H = 145, 145, 290


def build():
    parts = []
    with s3d.facets(16):
        # Twin-chamber water/carbide cylinder at z=0
        base = s3d.at(
            s3d.material(s3d.cylinder("carbide_water_tank", 108, 108), *BRASS),
            z=0,
        )
        parts.append(base)

        # Flared chrome parabolic reflector hood (z=108..210)
        hood = s3d.at(
            s3d.material(s3d.cone("chrome_reflector_hood", 96, 102, d2=145), *CHROME),
            z=108,
        )
        parts.append(hood)

        # Glowing flame core inside top of reflector
        flame = s3d.at(
            s3d.material(s3d.sphere("lantern_flame_core", 56), *FLAME),
            z=188,
        )
        parts.append(flame)

        # Top drip valve lever & wire bail handle (z=210..290)
        valve = s3d.at(
            s3d.material(s3d.cylinder("drip_valve_lever", 24, 26), *BRASS),
            z=210,
        )
        parts.append(valve)

        with s3d.facets(8):
            bail = s3d.wire(
                "bail_handle_wire",
                [(-58, 0, 195), (-58, 0, 268), (58, 0, 268), (58, 0, 195)],
                10,
            )
            parts.append(s3d.material(bail, *BRASS))

    return s3d.assembly("salvage_carbide_lantern", *parts)
