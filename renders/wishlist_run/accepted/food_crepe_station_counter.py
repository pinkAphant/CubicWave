"""Commercial dual-plate crepe maker station with batter dispenser and Nutella jars."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D8")
GRIDDLE = ("steel", "#23262C")
BIRCH = ("birch", "#D4B080")
BATTER = ("ceramic", "#F2E8D0")
CHOC = ("ceramic", "#4A2C1A")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Main brushed-steel counter housing (580 x 440 x 110 at z=0)
    housing = s3d.at(s3d.material(s3d.box("crepe_station_housing", 580, 440, 110), *STEEL), z=0)
    parts.append(housing)

    # Twin cast-iron circular griddles (d=240, h=24 at z=110)
    with s3d.facets(12):
        for side, gx in [("left", -140), ("right", 140)]:
            griddle = s3d.at(s3d.material(s3d.cylinder(f"crepe_griddle_{side}", 240, 24), *GRIDDLE), x=gx, y=-20, z=110)
            parts.append(griddle)

    # Wooden T-spreader resting on left griddle
    t_stem = s3d.at(s3d.material(s3d.box("crepe_t_spreader_stem", 18, 110, 14), *BIRCH), x=-140, y=-20, z=134)
    t_head = s3d.at(s3d.material(s3d.box("crepe_t_spreader_head", 96, 22, 14), *BIRCH), x=-140, y=24, z=134)
    parts.extend([t_stem, t_head])

    # Rear batter dispenser squeeze bottle + 2 Nutella jars
    with s3d.facets(8):
        batter_bottle = s3d.at(s3d.material(s3d.cylinder("crepe_batter_dispenser", 76, 140), *BATTER), x=-220, y=150, z=110)
        parts.append(batter_bottle)
        for idx, jx in enumerate((160, 240)):
            jar = s3d.at(s3d.material(s3d.cylinder(f"crepe_nutella_jar_{idx}", 64, 76), *CHOC), x=jx, y=150, z=110)
            lid = s3d.at(s3d.material(s3d.cylinder(f"crepe_nutella_lid_{idx}", 66, 14), *RUBBER), x=jx, y=150, z=186)
            parts.extend([jar, lid])

    return s3d.assembly("food_crepe_station_counter", *parts)
