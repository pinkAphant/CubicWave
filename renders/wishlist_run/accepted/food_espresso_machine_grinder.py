"""Dual-group polished chrome espresso machine paired with burr grinder."""
import sand3d as s3d

CHROME = ("chrome", "#DCE2E8")
DARK = ("painted_metal", "#23262C")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#D8EEF2")


def build():
    parts = []
    # Left espresso machine body (320 x 340 x 380 at x=-110)
    parts.append(s3d.at(s3d.material(s3d.box("espresso_base", 320, 340, 24), *CHROME), x=-110, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("espresso_back", 320, 140, 356), *CHROME), x=-110, y=100, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("espresso_top", 320, 340, 60), *CHROME), x=-110, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("espresso_group_head", 140, 120, 70), *BRASS), x=-110, y=-40, z=240))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("portafilter", 44, 90), *DARK), x=-110, y=-40, z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("steam_wand", 16, 140), *CHROME), x=-240, y=-60, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 56, 24), *BRASS), x=-110, y=-170, z=300, rx=90))
        # Right burr grinder (200 x 240 x 440 at x=170)
        parts.append(s3d.at(s3d.material(s3d.box("grinder_base", 200, 240, 220), *DARK), x=170, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_hopper", 160, 220), *GLASS), x=170, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_lid", 170, 20), *DARK), x=170, z=440))
    return s3d.assembly("food_espresso_machine_grinder", *parts)
