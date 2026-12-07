"""Crime-scene twin weighted stanchions with yellow caution tape beam (2200x420x1040mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#F4C400")
SEC = ("painted_metal", "#22262C")
LIGHT = ("light", "#FF3B30")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Twin weighted stanchion posts linked by yellow crime-scene tape bar
    parts.append(s3d.at(s3d.material(s3d.cylinder("base_1", 360, 60), *RUBBER), x=-980))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 940), *PRI), x=-980, z=60))
    parts.append(s3d.at(s3d.material(s3d.sphere("top_cap_3", 84), *SEC), x=-980, z=980))
    parts.append(s3d.at(s3d.material(s3d.cylinder("base_4", 360, 60), *RUBBER), x=980))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_5", 64, 940), *PRI), x=980, z=60))
    parts.append(s3d.at(s3d.material(s3d.sphere("top_cap_6", 84), *SEC), x=980, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("tape_upper_7", 1960, 18, 86), *PRI), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("tape_lower_8", 1960, 18, 86), *PRI), z=540))
    return s3d.assembly("police_barricade_crime_stanchions", *parts)
