"""Stylized low-poly fortune booth with beaded curtain and hanging censer."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3822")
CURTAIN = ("glass", "#C868A8")
BRASS = ("brass", "#C89832")
SMOKE = ("smoke", "#D8D8E0")
GLOW = ("light", "#FFD878")


def build():
    parts = []
    # Carved walnut doorway booth (1600 x 1200 x 2350)
    floor = s3d.at(s3d.material(s3d.box("booth_floor", 1600, 1200, 60), *WALNUT), z=0)
    back_wall = s3d.at(s3d.material(s3d.box("booth_back_wall", 1600, 80, 2290), *WALNUT), y=560, z=60)
    left_wall = s3d.at(s3d.material(s3d.box("booth_left_wall", 80, 1120, 2290), *WALNUT), x=-760, y=-40, z=60)
    right_wall = s3d.at(s3d.material(s3d.box("booth_right_wall", 80, 1120, 2290), *WALNUT), x=760, y=-40, z=60)
    roof = s3d.at(s3d.material(s3d.box("booth_roof", 1600, 1200, 100), *WALNUT), z=2250)
    counter = s3d.at(s3d.material(s3d.box("booth_counter", 1440, 320, 60), *WALNUT), y=-440, z=920)
    parts.extend([floor, back_wall, left_wall, right_wall, roof, counter])

    # Hanging beaded curtain strands across doorway
    with s3d.facets(6):
        for cx in range(-600, 601, 150):
            strand = s3d.at(s3d.material(s3d.cylinder(f"curtain_strand_{cx}", 24, 1400), *CURTAIN), x=cx, y=-560, z=850)
            parts.append(strand)

        # Hanging brass censer with glowing ember and smoke wisps
        censer_rope = s3d.at(s3d.material(s3d.cylinder("censer_rope", 16, 420), *BRASS), x=0, y=200, z=1830)
        censer = s3d.at(s3d.material(s3d.sphere("brass_censer", 160), *BRASS), x=0, y=200, z=1690)
        ember = s3d.at(s3d.material(s3d.sphere("censer_ember", 90), *GLOW), x=0, y=200, z=1810)
        smoke = s3d.at(s3d.material(s3d.cone("censer_smoke", 120, 320), *SMOKE), x=0, y=200, z=1880)
        parts.extend([censer_rope, censer, ember, smoke])

    return s3d.assembly("ev_fortune_booth_incense_curtain_stall", *parts)
