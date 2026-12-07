"""Open-air pre-arranged interior shelf dish-set insert cluster seated at z=0."""
import sand3d as s3d

CREAM = ("ceramic", "#F4F0E7")
SAGE = ("ceramic", "#8AA686")
COBALT = ("ceramic", "#2F5F90")


def build():
    parts = []
    # Left side stack of 4 cream ceramic 250 mm dinner plates (x=-250..0, y=-140..+110)
    with s3d.facets(16):
        for i in range(4):
            plate = s3d.at(
                s3d.material(s3d.cylinder(f"dinner_plate_{i}", 250, 18), *CREAM),
                x=-125,
                y=-15,
                z=i * 18,
            )
            parts.append(plate)

    # Center-right stack of 3 sage ceramic 150 mm cereal bowls (touching plates at flared rim, no z=0 overlap)
    with s3d.facets(12):
        for i in range(3):
            bowl = s3d.at(
                s3d.material(s3d.cone(f"cereal_bowl_{i}", 90, 55, d2=150), *SAGE),
                x=50,
                y=65,
                z=i * 55,
            )
            parts.append(bowl)

    # 2 cobalt ceramic mugs seated upright in front/right (touching each other and bowls)
    with s3d.facets(10):
        mug_1 = s3d.at(s3d.material(s3d.cylinder("cobalt_mug_1", 92, 108), *COBALT), x=122, y=-54, z=0)
        mug_2 = s3d.at(s3d.material(s3d.cylinder("cobalt_mug_2", 92, 108), *COBALT), x=144, y=30, z=0)
        parts.extend([mug_1, mug_2])

    # Mug handles anchored directly into mug bodies (reaches x=+250 -> total X = 500 mm)
    h1 = s3d.at(s3d.material(s3d.box("mug_handle_1", 32, 14, 60), *COBALT), x=176, y=-54, z=24)
    h2 = s3d.at(s3d.material(s3d.box("mug_handle_2", 70, 14, 60), *COBALT), x=215, y=30, z=24)
    parts.extend([h1, h2])

    return s3d.assembly("kit_dish_insert_plates_bowls_mugs", *parts)
