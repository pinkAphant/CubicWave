"""Retro pneumatic spark-plug sandblaster with top plug boot and pressure gauge."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
RUBBER = ("rubber", "#222428")
BRASS = ("brass", "#D8A84E")
STEEL = ("brushed_steel", "#B8C0C8")

WIDTH = 280
DEPTH = 260
HEIGHT = 340


def build():
    parts = []
    with s3d.facets(12):
        # Base flange + red canister body + top dome cap
        base_flange = s3d.at(
            s3d.material(s3d.cylinder("blaster_base_flange", 220, 24), *RED),
            x=0,
            y=0,
            z=0,
        )
        canister = s3d.at(
            s3d.material(s3d.cylinder("blaster_canister", 200, 220), *RED),
            x=0,
            y=0,
            z=24,
        )
        top_dome = s3d.at(
            s3d.material(s3d.cylinder("blaster_top_dome", 210, 28), *RED),
            x=0,
            y=0,
            z=244,
        )
        # Top rubber plug boot + brass air valve button
        plug_boot = s3d.at(
            s3d.material(s3d.cylinder("rubber_plug_boot", 96, 48), *RUBBER),
            x=0,
            y=0,
            z=272,
        )
        air_valve = s3d.at(
            s3d.material(s3d.cylinder("brass_air_valve", 32, 24), *BRASS),
            x=68,
            y=0,
            z=268,
        )
        # Front pressure gauge + steel hose nozzle
        gauge_bezel = s3d.at(
            s3d.material(s3d.cylinder("pressure_gauge_bezel", 64, 24), *BRASS),
            x=-48,
            y=-96,
            z=170,
            rx=90,
        )
        gauge_face = s3d.at(
            s3d.material(s3d.cylinder("pressure_gauge_face", 52, 12), *STEEL),
            x=-48,
            y=-116,
            z=170,
            rx=90,
        )
        nozzle = s3d.at(
            s3d.material(s3d.cylinder("steel_hose_nozzle", 28, 110), *STEEL),
            x=96,
            y=-30,
            z=120,
            ry=65,
        )
        parts.extend([base_flange, canister, top_dome, plug_boot, air_valve, gauge_bezel, gauge_face, nozzle])

    return s3d.assembly("bench_spark_plug_cleaner", *parts)
