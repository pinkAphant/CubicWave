"""Beehive clay dome kiln furnace with arched fuel mouth and flue 940x940x1260 mm."""
import sand3d as s3d

CLAY = ("ceramic", "#A66A4A")
BRICK = ("rock", "#854D38")
EMBER = ("light", "#FF6E24")
WOOD = ("bark", "#5C4028")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hearth_pad", 940, 180), *BRICK), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("kiln_dome", 840), *CLAY), z=140))
        parts.append(s3d.at(s3d.material(s3d.tube("flue_pipe", 220, 150, 340), *BRICK), z=920))
    parts.append(s3d.at(s3d.material(s3d.box("fire_tunnel", 340, 260, 260), *BRICK), y=-390, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("ember_bed", 260, 200, 80), *EMBER), y=-430, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("fuel_log_1", 280, 60, 60), *WOOD), x=-220, y=-420, z=0, rz=22))
    return s3d.assembly("furnace_clay_dome", *parts)
