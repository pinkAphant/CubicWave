"""Shenmue PS2-style tea_garden bay window unit seated at z=0: bamboo (#b5a167) and dark bronze (#4a3d2e) real projecting wooden bay window with sill planter box, mullions, and tiled mini-roof. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BAMBOO = ("oak", "#b5a167")
BRONZE = ("steel", "#4a3d2e")
GLASS = ("glass", "#9fd4e8")
SOIL = ("soil", "#4a3828")
TERRA = ("ceramic", "#8a4d38")


def build():
    parts = []
    # Projecting bay window frame seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("bay_sill", 1400, 500, 80), *BAMBOO), y=-250, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bay_l", 80, 500, 1320), *BAMBOO), x=-660, y=-250, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("bay_r", 80, 500, 1320), *BAMBOO), x=660, y=-250, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("bay_glass", 1240, 24, 1140), *GLASS), y=-250, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bay_mullion", 40, 40, 1140), *BRONZE), y=-250, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("bay_roof", 1400, 500, 80), *TERRA), y=-250, z=1400))
    # Sill planter box with soil bed and bamboo stalks
    parts.append(s3d.at(s3d.material(s3d.box("planter_box", 420, 220, 220), *BAMBOO), x=420, y=-420, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("planter_soil", 380, 180, 40), *SOIL), x=420, y=-420, z=280))
    with s3d.facets(8):
        for i, sx in enumerate((-120, -40, 40, 120)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"planter_stalk_{i}", 24, 320), *BAMBOO), x=420 + sx, y=-420, z=300))
    return s3d.assembly("shenmue_tea_bay_window_unit", *parts)
