"""Vintage calcium-carbide acetylene gas generator pot with conical hopper."""
import sand3d as s3d

TANK = ("painted_metal", "#6D4128")
BRASS = ("brass", "#C49A42")
IRON = ("steel", "#34383E")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_base_ring", 520, 40), *IRON), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_tank", 480, 620), *TANK), z=40))
        parts.append(s3d.at(s3d.material(s3d.cone("carbide_hopper", 480, 480, d2=120), *TANK), z=660))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_cap", 140, 40), *BRASS), z=1100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flash_arrestor", 64, 220), *BRASS), x=260, z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_stem", 24, 120), *BRASS), x=-260, z=480, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 110, 40), *BRASS), x=-280, z=540, ry=90))
    return s3d.assembly("welding_acetylene_gen_pot", *parts)
