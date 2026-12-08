"""Pitched-roof wooden mason-bee solitary insect hotel."""
import sand3d as s3d

PINE = ("pine", "#C6935A")
OAK = ("oak", "#D4A86A")
BARK = ("bark", "#6E4427")


def build():
    parts = []
    # Pitched-roof wooden house (220 x 140 x 340)
    parts.append(s3d.at(s3d.material(s3d.box("house_floor", 220, 140, 20), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("house_back", 220, 16, 220), *PINE), y=62, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("house_side_l", 16, 124, 220), *PINE), x=-102, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("house_side_r", 16, 124, 220), *PINE), x=102, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("house_roof", 220, 140, 100), *BARK), z=240))

    # Drilled bamboo tubes and pinecones inside
    with s3d.facets(8):
        for i, tx in enumerate((-60, -20, 20, 60)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bamboo_tube_{i}", 28, 180), *OAK), x=tx, y=20, z=20))
        for i, cx in enumerate((-40, 0, 40)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pinecone_{i}", 36), *BARK), x=cx, y=-20, z=20))

    return s3d.assembly("pet_bee_hotel_mason_wood", *parts)
