"""Glass hermit crab habitat with sand beach, spare shells, and cholla wood."""
import sand3d as s3d

GLASS = ("glass", "#E6F4FA")
SAND = ("sand", "#E8D4A8")
BARK = ("bark", "#8C6238")
WATER = ("water", "#9BE0FA")
SHELL_A = ("ceramic", "#D98A6A")
SHELL_B = ("ceramic", "#B89472")


def build():
    parts = []
    # Glass tank base and walls (480 x 260 x 280)
    parts.append(s3d.at(s3d.material(s3d.box("tank_floor", 480, 260, 16), *GLASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tank_back", 480, 12, 264), *GLASS), y=124, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_left", 12, 248, 264), *GLASS), x=-234, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_right", 12, 248, 264), *GLASS), x=234, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_front", 456, 12, 264), *GLASS), y=-124, z=16))

    # Sand beach slope
    parts.append(s3d.at(s3d.material(s3d.wedge("sand_beach", 456, 248, 110, top=40), *SAND), z=16))

    # Water dish
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_dish", 140, 24), *WATER), x=120, y=-40, z=16))

        # Cholla climbing log
        parts.append(s3d.at(s3d.material(s3d.cylinder("cholla_log", 36, 220), *BARK), x=-140, y=40, z=16, ry=24))

        # Spare spiral shells
        for i, (sx, sy, mat) in enumerate(((-60, -60, SHELL_A), (20, -70, SHELL_B), (160, 40, SHELL_A))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"shell_{i}", 56, 64, d2=16), *mat), x=sx, y=sy, z=16, ry=18))

    return s3d.assembly("pet_hermit_crab_beach_tank", *parts)
