"""Napping garden gnome stretched out on a miniature log bench (280x190x260mm)."""
import sand3d as s3d

BARK = ("bark", "#6E4427")
COAT = ("ceramic", "#24A848")
HAT = ("ceramic", "#D42626")
BEARD = ("snow", "#F6F6F2")
SKIN = ("ceramic", "#E8B894")


def build():
    parts = []
    # Miniature log bench seated at z=0
    with s3d.facets(8):
        for ly in (-62, 62):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bench_leg_{ly}", 34, 110), *BARK), x=-95, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bench_leg_f_{ly}", 34, 110), *BARK), x=95, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bench_log_seat", 56, 280), *BARK), x=-140, z=110, ry=90))

    # Stretched-out napping gnome lying across the log seat
    parts.append(s3d.at(s3d.material(s3d.box("gnome_coat", 115, 95, 68), *COAT), x=-25, z=166))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_head", 68), *SKIN), x=58, z=192))
        parts.append(s3d.at(s3d.material(s3d.cone("gnome_hat", 76, 115, d2=10), *HAT), x=58, z=225, ry=22))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_beard", 56), *BEARD), x=42, z=172))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_foot_l", 36), *BARK), x=-95, z=166))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_foot_r", 36), *BARK), x=-95, z=166, y=42))

    return s3d.assembly("cozy_garden_gnome_sleepy_bench", *parts)
