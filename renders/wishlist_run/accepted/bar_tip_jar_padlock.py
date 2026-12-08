"""Clear glass slotted bar tip box with brass padlock and folded bills."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
BRASS = ("brass", "#c49c42")
FABRIC = ("fabric", "#4c8c58")


def build():
    parts = []
    # Clear glass slotted bar tip box seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("glass_box_base", 180, 180, 12), *GLASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("glass_box_wall_l", 12, 180, 148), *GLASS), x=-84, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("glass_box_wall_r", 12, 180, 148), *GLASS), x=84, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("glass_box_wall_f", 156, 12, 148), *GLASS), y=-84, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("glass_box_wall_b", 156, 12, 148), *GLASS), y=84, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("glass_box_lid", 180, 180, 12), *GLASS), z=160))

    # Folded green bills inside
    parts.append(s3d.at(s3d.material(s3d.box("folded_bills", 120, 120, 48), *FABRIC), z=12))

    # Brass hasp padlock on front
    parts.append(s3d.at(s3d.material(s3d.box("padlock_body", 48, 18, 48), *BRASS), y=-96, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_shackle", 32, 12, 28), *BRASS), y=-96, z=158))

    return s3d.assembly("bar_tip_jar_padlock", *parts)
