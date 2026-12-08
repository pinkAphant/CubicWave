"""Digital tabletop reptile egg incubator mini-fridge with glass door and temp readout."""
import sand3d as s3d

WHITE = ("plastic", "#F4F4F0")
GLASS = ("glass", "#D8EEF4")
RED = ("light", "#FF4242")
SOIL = ("soil", "#5A422C")
EGG = ("ceramic", "#F2EAD8")
HANDLE = ("plastic", "#3A4048")


def build():
    parts = []
    # Insulated cabinet (340 x 340 x 420)
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 340, 340, 24), *WHITE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 340, 24, 396), *WHITE), y=158, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("cab_left", 24, 316, 396), *WHITE), x=-158, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("cab_right", 24, 316, 396), *WHITE), x=158, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 340, 340, 24), *WHITE), z=420))

    # Front glass door + handle + red temp readout
    parts.append(s3d.at(s3d.material(s3d.box("glass_door", 292, 16, 372), *GLASS), y=-162, z=34))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 20, 20, 110), *HANDLE), x=124, y=-176, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("temp_readout", 96, 14, 36), *RED), x=-80, y=-172, z=360))

    # Interior soil bed + 3 incubating eggs
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 280, 280, 48), *SOIL), z=24))
    with s3d.facets(8):
        for i, ex in enumerate((-75, 0, 75)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"egg_{i}", 56), *EGG), x=ex, y=-20, z=72))

    return s3d.assembly("pet_reptile_incubator_box", *parts)
