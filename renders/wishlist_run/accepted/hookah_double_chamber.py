"""Double-bulb `glass` (#d4eef4) stacked-vase hookah seated at z=0 with `chrome` (#bcc4cc) central diffuser column and dual purge balls."""
import sand3d as s3d

GLASS = ("glass", "#d4eef4")
CHROME = ("chrome", "#bcc4cc")
CLAY = ("ceramic", "#8C4A36")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("lower_bulb", 120, 220, 240), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.sphere("upper_bulb", 200), *GLASS), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("diffuser_column", 28, 560), *CHROME), z=220))
        parts.append(s3d.at(s3d.material(s3d.cone("clay_pot", 90, 120, 160), *CLAY), z=560))
        parts.append(s3d.at(s3d.material(s3d.sphere("purge_ball_l", 44), *BRASS), x=-110, z=280))
        parts.append(s3d.at(s3d.material(s3d.sphere("purge_ball_r", 44), *BRASS), x=110, z=280))
    return s3d.assembly("hookah_double_chamber", *parts)
