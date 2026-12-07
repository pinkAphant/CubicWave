"""Two-tier stacked matte-black desktop letter tray with document reams and tabs."""
import sand3d as s3d

BLACK_METAL = ("painted_metal", "#2D3138")
PAPER = ("plastic", "#F2EFE8")
MANILA = ("birch", "#D9BA7C")


def _tray(prefix, z0):
    base = s3d.at(s3d.material(s3d.box(f"{prefix}_base", 260, 340, 12), *BLACK_METAL), z=z0)
    wall_l = s3d.at(s3d.material(s3d.box(f"{prefix}_wall_l", 12, 340, 34), *BLACK_METAL), x=-124, z=z0 + 12)
    wall_r = s3d.at(s3d.material(s3d.box(f"{prefix}_wall_r", 12, 340, 34), *BLACK_METAL), x=124, z=z0 + 12)
    wall_b = s3d.at(s3d.material(s3d.box(f"{prefix}_wall_b", 236, 12, 34), *BLACK_METAL), y=164, z=z0 + 12)
    ream = s3d.at(s3d.material(s3d.box(f"{prefix}_paper_ream", 220, 300, 26), *PAPER), y=-10, z=z0 + 12)
    tab = s3d.at(s3d.material(s3d.box(f"{prefix}_manila_tab", 68, 22, 12), *MANILA), x=-54, y=-152, z=z0 + 36)
    return [base, wall_l, wall_r, wall_b, ream, tab]


def build():
    parts = []
    parts.extend(_tray("lower_tray", 0))
    for name, px, py in [
        ("riser_fl", -122, -162),
        ("riser_fr", 122, -162),
        ("riser_bl", -122, 162),
        ("riser_br", 122, 162),
    ]:
        parts.append(
            s3d.at(s3d.material(s3d.box(name, 14, 14, 76), *BLACK_METAL), x=px, y=py, z=46)
        )
    parts.extend(_tray("upper_tray", 122))
    return s3d.assembly("desk_letter_tray_double", *parts)
