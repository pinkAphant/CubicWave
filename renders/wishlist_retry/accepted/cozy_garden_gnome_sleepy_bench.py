"""Napping garden gnome stretched out on a miniature log bench (280x190x260mm)."""
import sand3d as s3d

BARK = ("bark", "#6E4427")
COAT = ("ceramic", "#24A848")
HAT = ("ceramic", "#D42626")
BEARD = ("snow", "#F6F6F2")
SKIN = ("ceramic", "#F0C8A0")


def build():
    parts = []
    # Miniature log bench seated at z=0
    with s3d.facets(10):
        for ly in (-55, 55):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bench_leg_{ly}", 36, 110), *BARK), x=-95, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bench_leg_f_{ly}", 36, 110), *BARK), x=95, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 280, 190, 26), *BARK), z=105))

    # Stretched-out napping gnome lying across the bench
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gnome_coat", 96, 145), *COAT), x=-115, z=165, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_head", 76), *SKIN), x=45, z=155))
        parts.append(s3d.at(s3d.material(s3d.cone("gnome_beard", 64, 95), *BEARD), x=65, z=140, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("gnome_hat", 86, 130), *HAT), x=40, z=185, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_nose", 26), *SKIN), x=82, z=185))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_boot_l", 42), *BARK), x=-125, y=-26, z=131))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_boot_r", 42), *BARK), x=-125, y=26, z=131))
    return s3d.assembly("cozy_garden_gnome_sleepy_bench", *parts)
