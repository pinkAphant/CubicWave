"""Reinforced steel fire pit bowl on tripod feet with stacked firewood 980x980x620 mm."""
import sand3d as s3d

BOWL = ("steel", "#383C42")
LOG = ("bark", "#60442B")
EMBER = ("light", "#FF6A20")
ROCK = ("rock", "#767470")


def build():
    parts = []
    for ang in (0, 120, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{ang}", 70, 120, 240), *BOWL), y=-340, z=0, rz=ang))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("pit_bowl", 520, 320, d2=960), *BOWL), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coals", 740, 120), *EMBER), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("log_1", 90, 560), *LOG), x=-260, z=520, ry=84, rz=24))
    return s3d.assembly("campfire_skull_pit", *parts)
