"""Assorted tabletop polyhedral dice set resting on a small felt tray (120x90x32 mm)."""
import sand3d as s3d

TRAY = ("walnut", "#4E301B")
FELT = ("velvet", "#1E5E38")
D20 = ("glossy_plastic", "#D42626")
D12 = ("glossy_plastic", "#2A68C8")
D8 = ("glossy_plastic", "#E5B83B")
D6 = ("glossy_plastic", "#F4F4F0")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("dice_tray", 120, 90, 14), *TRAY), 2),
        s3d.at(s3d.material(s3d.box("dice_felt", 108, 78, 3), *FELT), z=12),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("d6_die", 18, 18, 18), *D6), 2), x=-32, y=-14, z=15, rz=24),
    ]
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.sphere("d20_die", 24), *D20), x=14, y=-12, z=15))
        parts.append(s3d.at(s3d.material(s3d.sphere("d12_die", 22), *D12), x=28, y=16, z=15))
        parts.append(s3d.at(s3d.material(s3d.cone("d8_die", 22, 22, 0), *D8), x=-12, y=18, z=15))
    return s3d.assembly("junk_dice_polyhedral_set", *parts)
