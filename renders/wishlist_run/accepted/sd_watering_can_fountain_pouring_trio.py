"""Stacked pouring watering-can spring fountain with oak basin and copper cans."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
WATER = ("water", "#6AC4E2")
COPPER = ("copper", "#B86B3A")
STEEL = ("steel", "#32383E")

WIDTH = 580
DEPTH = 580
HEIGHT = 960


def build():
    parts = []
    with s3d.facets(12):
        basin_outer = s3d.at(s3d.cylinder("oak_half_barrel_basin", 580, 260), z=0)
        basin_cut = s3d.at(s3d.cylinder("basin_water_cavity", 500, 220), z=60)
        parts.append(s3d.material(s3d.cut(basin_outer, basin_cut), *OAK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("basin_water_surface", 490, 140), z=60), *WATER))

    for i, (cx, cy, cz) in enumerate([(-120, -60, 320), (120, 60, 560), (0, -40, 780)]):
        with s3d.facets(8):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"steel_support_rod_{i}", 24, cz - 40), x=cx, y=cy, z=40), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"copper_can_body_{i}", 160, 160, 140), x=cx, y=cy, z=cz), *COPPER))
        parts.append(s3d.material(s3d.at(s3d.box(f"copper_can_spout_{i}", 110, 24, 24), x=cx + 120, y=cy, z=cz + 60, ry=-25), *COPPER))
        parts.append(s3d.material(s3d.at(s3d.box(f"copper_can_handle_{i}", 24, 120, 60), x=cx - 90, y=cy, z=cz + 40), *COPPER))

    with s3d.facets(6):
        parts.append(s3d.material(s3d.at(s3d.cylinder("falling_water_stream", 36, 720), x=-120, y=-60, z=120), *WATER))
        parts.append(s3d.material(s3d.at(s3d.cylinder("falling_water_stream_2", 36, 480), x=120, y=60, z=360), *WATER))
    return s3d.assembly("sd_watering_can_fountain_pouring_trio", *parts)
