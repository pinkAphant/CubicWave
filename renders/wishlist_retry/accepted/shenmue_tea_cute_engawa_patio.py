"""Cute raised bamboo engawa patio with stepping stone, low rail, and lantern."""
import sand3d as s3d

BAMBOO = ("oak", "#b5a167")
BRONZE = ("steel", "#4a3d2e")
STONE = ("rock", "#7d807a")
LANTERN = ("light", "#ffd98a")


def build():
    parts = []
    for sx in (-1020, 1020):
        for sy in (-460, 460):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 90, 90, 220), *BRONZE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("deck_frame", 2200, 1200, 100), *BRONZE), z=220))
    for i in range(10):
        parts.append(s3d.at(s3d.material(s3d.box(f"plank_{i}", 210, 1160, 30), *BAMBOO), x=-990 + i * 220, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("step", 900, 260, 120), *STONE), y=-720, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_l", 70, 70, 520), *BAMBOO), x=-1020, y=520, z=350))
    parts.append(s3d.at(s3d.material(s3d.box("rail_post_r", 70, 70, 520), *BAMBOO), x=1020, y=520, z=350))
    parts.append(s3d.at(s3d.material(s3d.box("rail_bar", 2100, 60, 60), *BAMBOO), y=520, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_base", 220, 220, 80), *STONE), x=760, y=320, z=350))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_glow", 150, 150, 220), *LANTERN), x=760, y=320, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_cap", 260, 260, 70), *BRONZE), x=760, y=320, z=650))
    return s3d.assembly("shenmue_tea_cute_engawa_patio", *parts)
