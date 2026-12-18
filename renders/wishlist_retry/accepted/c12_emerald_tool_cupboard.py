"""Rust C12 emerald skin tool cupboard seated at z=0: deep emerald (#146b3a) and polished brass (#d4a843) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WOOD = ("oak", "#146b3a")
TRIM = ("brass", "#d4a843")
IRON = ("steel", "#34383d")
PAPER = ("fabric", "#e8e0c8")
LOCK = ("brass", "#d4a843")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 500, 60), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 780, 40, 1320), *WOOD), y=220, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall", 40, 460, 1320), *WOOD), x=-380, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall", 40, 460, 1320), *WOOD), x=380, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("shelf", 720, 420, 30), *WOOD), z=420))
    parts.append(s3d.at(s3d.material(s3d.box("shelf", 720, 420, 30), *WOOD), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("shelf", 720, 420, 30), *WOOD), z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 800, 500, 70), *WOOD), z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("door", 340, 30, 1300), *WOOD), x=-180, y=-225, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door", 340, 30, 1300), *WOOD), x=180, y=-225, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_trim", 240, 16, 1080), *TRIM), x=-180, y=-248, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("door_trim", 240, 16, 1080), *TRIM), x=180, y=-248, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("latch_plate", 120, 20, 180), *IRON), x=0, y=-250, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 80, 40, 80), *LOCK), x=0, y=-270, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_roll", 280, 280, 60), *PAPER), x=0, y=0, z=850))
    return s3d.assembly("c12_emerald_tool_cupboard", *parts)
