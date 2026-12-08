"""Four-slot smart AA/AAA charger with two loaded cells and status lights."""
import sand3d as s3d

WIDTH = 72
DEPTH = 118
HEIGHT = 34
FLOOR_H = 10
WALL_H = 24

PLASTIC = ("plastic", "#2C3038")
STEEL = ("steel", "#9AA2AC")
CELL = ("copper", "#C87432")
LIGHT = ("light", "#48E078")


def build():
    parts = [s3d.at(s3d.material(s3d.box("charger_floor", WIDTH, DEPTH, FLOOR_H), *PLASTIC), z=0)]
    for name, x in (("left_outer_wall", -32), ("right_outer_wall", 32)):
        parts.append(s3d.at(s3d.material(s3d.box(name, 8, DEPTH, WALL_H), *PLASTIC), x=x, z=10))
    for name, y in (("front_end_wall", -55), ("rear_end_wall", 55)):
        parts.append(s3d.at(s3d.material(s3d.box(name, 56, 8, WALL_H), *PLASTIC), y=y, z=10))
    for index, x in enumerate((-16, 0, 16), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"slot_divider_{index}", 8, 102, 16), *PLASTIC), x=x, z=10))
    for index, x in enumerate((-24, -8, 8, 24), 1):
        slider = s3d.at(s3d.material(s3d.box(f"spring_slider_bay_{index}", 10, 84, 10), *STEEL), x=x, z=10)
        status = s3d.at(s3d.material(s3d.box(f"status_bar_{index}", 8, 8, 10), *LIGHT), x=x, y=-45, z=24)
        parts.extend([slider, status])
    for index, x in enumerate((-24, 24), 1):
        with s3d.facets(12):
            cell = s3d.at(s3d.material(s3d.cylinder(f"loaded_aa_cell_{index}", 12, 56), *CELL), x=x, y=5, z=22, rx=90)
        parts.append(cell)
    return s3d.assembly("battery_charger_4slot", *parts)
