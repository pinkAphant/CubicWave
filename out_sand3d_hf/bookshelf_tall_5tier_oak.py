"""Tall 5-tier open oak bookshelf 900x340x1960 mm."""
import sand3d as s3d

OAK = ("oak", "#A57848")


def build():
    parts = []
    kick = s3d.material(s3d.box("toe_kick", 852, 280, 80), *OAK)
    kick = s3d.at(kick, y=30, z=0)
    parts.append(kick)
    for i, lx in enumerate((-438, 438)):
        side = s3d.material(s3d.box("side_panel_%d" % i, 24, 340, 1856), *OAK)
        side = s3d.at(side, x=lx, z=80)
        parts.append(side)
    back = s3d.material(s3d.box("back_board", 852, 20, 1856), *OAK)
    back = s3d.at(back, y=150, z=80)
    parts.append(back)
    # Shelf slabs (tops at 104, 473, 842, 1211, 1580) nested between sides and back
    for i, zb in enumerate((84, 453, 822, 1191, 1560)):
        sh = s3d.material(s3d.box("shelf_%d" % i, 852, 320, 20), *OAK)
        sh = s3d.at(sh, z=zb)
        parts.append(sh)
    crown = s3d.material(s3d.box("crown_cap", 900, 340, 24), *OAK)
    crown = s3d.at(crown, z=1936)
    crown = s3d.chamfer(crown, 10)
    parts.append(crown)
    return s3d.assembly("bookshelf_tall_5tier_oak", *parts)
