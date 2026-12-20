"""Basilisk venom-fang trophy with a carved rock plinth and twin curved fangs."""
import sand3d as s3d

ROCK = ("rock", "#4e5450")
VELVET = ("velvet", "#2c5e38")
FANG = ("plastic", "#e4dec8")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("octagonal_rock_plinth", 520, 120), *ROCK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("carved_rock_column", 300, 560), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rock_capital", 420, 80), *ROCK), z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("velvet_display_cushion", 360, 60), *VELVET), z=760))
        for side in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cone(f"curved_basilisk_fang_{side}", 100, 480, d2=12), *FANG), x=side * 75, z=820, ry=side * 12))
    return s3d.assembly("monster_trophy_basilisk_fang", *parts)
