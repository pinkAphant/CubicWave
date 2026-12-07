"""Compact chrome-trimmed tabletop diner selector jukebox (440x320x480mm)."""
import sand3d as s3d

WOOD = ("walnut", "#2E6A78")
CHROME = ("chrome", "#D2D8DE")
NEON1 = ("light", "#FF8C36")
NEON2 = ("light", "#58F2FF")
GLASS = ("glass", "#E0F2F6")
DARK = ("steel", "#222428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("table_base", 440, 320, 80), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("selector_body", 420, 300, 340), *WOOD), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("title_window", 350, 18, 180), *NEON1), y=-160, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("top_arch_cap", 380, 280, 60), *NEON2), z=420))
    return s3d.assembly("retro_jukebox_diner_tabletop", *parts)
