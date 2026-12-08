"""Wooden window box cradling three terracotta pots of basil, rosemary, and mint."""
import sand3d as s3d

PINE = ("pine", "#B58352")
TERRA = ("ceramic", "#B85A3A")
SOIL = ("soil", "#3B281A")
LEAF_A = ("leaf", "#248A3E")
LEAF_B = ("leaf", "#3A7A4A")


def build():
    parts = []
    # Wooden window box crate (420 x 150 x 110)
    parts.append(s3d.at(s3d.material(s3d.box("crate_floor", 420, 150, 16), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_front", 420, 16, 94), *PINE), y=-67, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("crate_back", 420, 16, 94), *PINE), y=67, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("crate_left", 16, 118, 94), *PINE), x=-202, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("crate_right", 16, 118, 94), *PINE), x=202, z=16))

    # Three terracotta pots with soil and herb sprigs
    with s3d.facets(8):
        for idx, px in enumerate((-130, 0, 130)):
            pot = s3d.at(s3d.material(s3d.cone(f"terra_pot_{idx}", 76, 86, d2=96), *TERRA), x=px, z=16)
            soil = s3d.at(s3d.material(s3d.cylinder(f"pot_soil_{idx}", 84, 14), *SOIL), x=px, z=96)
            parts.extend([pot, soil])
            for s_idx, (sx, sy, sh) in enumerate(((-18, -10, 58), (16, 12, 68), (0, -16, 52), (0, 14, 60))):
                mat = LEAF_A if (idx + s_idx) % 2 == 0 else LEAF_B
                sprig = s3d.at(s3d.material(s3d.cone(f"herb_{idx}_{s_idx}", 22, sh, d2=6), *mat), x=px + sx, y=sy, z=108)
                parts.append(sprig)

    return s3d.assembly("cozy_terracotta_herb_planter_box", *parts)
