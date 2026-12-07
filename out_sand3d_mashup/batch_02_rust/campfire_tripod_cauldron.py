"""Iron tripod campfire with suspended cooking cauldron over glowing logs 1040x1040x1480 mm."""
import sand3d as s3d

STONE = ("rock", "#686662")
IRON = ("steel", "#34383D")
LOG = ("bark", "#5C4028")
EMBER = ("light", "#FF681E")


def build():
    parts = []
    with s3d.facets(10):
        for ang in range(0, 360, 45):
            parts.append(s3d.at(s3d.material(s3d.box(f"stone_{ang}", 180, 140, 150), *STONE), y=-360, z=0, rz=ang))
        parts.append(s3d.at(s3d.material(s3d.cone("embers", 380, 260, d2=60), *EMBER), z=40))
        parts.append(s3d.at(s3d.material(s3d.sphere("cauldron", 420), *IRON), z=460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chain", 28, 560), *IRON), z=860))
    for ang in (0, 120, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"tripod_{ang}", 42, 42, 1520), *IRON), y=-460, z=16, rx=-18, rz=ang))
    return s3d.assembly("campfire_tripod_cauldron", *parts)
