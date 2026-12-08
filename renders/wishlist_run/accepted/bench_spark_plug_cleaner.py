"""Retro pneumatic spark-plug sandblaster with canister, boot, valve, and gauge."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
RUBBER = ("rubber", "#222428")
BRASS = ("brass", "#D8A84E")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("blaster_canister", 260, 220), *RED), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canister_top_rim", 268, 24), *RED), z=216))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plug_boot", 110, 100), *RUBBER), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("air_valve_button", 36, 24), *BRASS), x=96, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 64, 24), *STEEL), x=-96, y=-96, z=150, rx=90))
    return s3d.assembly("bench_spark_plug_cleaner", *parts)
