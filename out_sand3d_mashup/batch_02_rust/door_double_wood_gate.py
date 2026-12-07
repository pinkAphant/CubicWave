"""Double wooden plank base doors in timber frame with cross braces 1840x240x2220 mm."""
import sand3d as s3d

WOOD = ("pine", "#A67C4E")
FRAME = ("walnut", "#6E4B2E")
IRON = ("steel", "#3B3F44")
LOCK = ("brass", "#B8903C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1840, 240, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 240, 2172), *FRAME), x=-865, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 240, 2172), *FRAME), x=865, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1840, 240, 130), *FRAME), z=2090))
    parts.append(s3d.at(s3d.material(s3d.box("leaf_l", 794, 68, 2030), *WOOD), x=-403, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("leaf_r", 794, 68, 2030), *WOOD), x=403, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("bar_t_-403", 734, 26, 70), *IRON), x=-403, y=-42, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("bar_b_-403", 734, 26, 70), *IRON), x=-403, y=-42, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("bar_t_403", 734, 26, 70), *IRON), x=403, y=-42, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("bar_b_403", 734, 26, 70), *IRON), x=403, y=-42, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("keylock", 90, 44, 120), *LOCK), x=90, y=-50, z=1040))
    return s3d.assembly("door_double_wood_gate", *parts)
