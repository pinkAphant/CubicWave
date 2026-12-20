"""Compact hinged acid-green and corroded-iron toxic stash crate."""
import sand3d as s3d

GREEN = ("painted_metal", "#65c728")
IRON = ("steel", "#4a4e52")
LOCK = ("brass", "#c9a24a")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("crate_floor", 350, 380, 24), *IRON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_back", 350, 24, 496), *GREEN), y=178, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("crate_front", 350, 24, 496), *GREEN), y=-178, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("crate_side_l", 24, 332, 496), *GREEN), x=-163, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("crate_side_r", 24, 332, 496), *GREEN), x=163, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 350, 380, 30), *GREEN), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 48, 24, 90), *LOCK), y=-190, z=480))
    return s3d.assembly("c12_toxic_small_wood_box", *parts)
