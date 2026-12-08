"""Stylized low-poly 4-post Olympic power cage with pull-up bar, J-cups, spotter arms, and loaded barbell."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
RUBBER = ("rubber", "#1E2022")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    # 4-post power cage (1550 x 1450 x 2250)
    for sx in (-725, 725):
        for sy in (-675, 675):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 70, 70, 2250), *STEEL), x=sx, y=sy, z=0))

    # Top cross beams
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_l", 70, 1420, 70), *STEEL), x=-725, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_r", 70, 1420, 70), *STEEL), x=725, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_front", 1520, 70, 70), *STEEL), y=-675, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_back", 1520, 70, 70), *STEEL), y=675, z=2180))

    # Pull-up bar spanning front posts
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pullup_bar", 32, 1450), *CHROME), x=-725, y=-675, z=2080, ry=90))

    # J-cups & safety spotter arms on inner faces of front posts
    for sx in (-680, 680):
        parts.append(s3d.at(s3d.material(s3d.box(f"jcup_{sx}", 40, 120, 40), *STEEL), x=sx, y=-605, z=1320))
        parts.append(s3d.at(s3d.material(s3d.box(f"spotter_{sx}", 40, 260, 40), *STEEL), x=sx, y=-535, z=920))

    # Loaded Olympic barbell resting on J-cups at z=1360
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("olympic_bar", 28, 2200), *CHROME), x=-1100, y=-675, z=1360, ry=90))
        for sx in (-920, 920):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"plate_{sx}", 450, 56), *RUBBER), x=sx - 28, y=-675, z=1360, ry=90))

    return s3d.assembly("ev_fitness_combat_olympic_squat_rack", *parts)
