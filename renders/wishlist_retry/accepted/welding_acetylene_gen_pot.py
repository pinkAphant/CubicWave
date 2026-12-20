"""Vintage calcium-carbide acetylene gas generator pot with conical hopper."""
import sand3d as s3d

TANK = ("painted_metal", "#6D4128")
BRASS = ("brass", "#C49A42")
IRON = ("steel", "#34383E")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_base_ring", 520, 36), *IRON), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_tank", 480, 620), *TANK), z=36))
        parts.append(s3d.at(s3d.material(s3d.cone("carbide_hopper", 480, 420, d2=120), *TANK), z=656))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_neck", 120, 64), *BRASS), z=1076))
        # Brass pressure gauge on front
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_stem", 24, 120), *BRASS), y=-230, z=420, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_dial", 110, 44), *BRASS), y=-340, z=420, rx=90))
        # Flash-arrestor valve on side
        parts.append(s3d.at(s3d.material(s3d.cylinder("flash_arrestor", 64, 180), *BRASS), x=230, z=380))
    return s3d.assembly("welding_acetylene_gen_pot", *parts)
