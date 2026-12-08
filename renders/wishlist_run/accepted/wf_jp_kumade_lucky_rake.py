"""Ornate Tori-no-Ichi kumade bamboo lucky rake packed with gold coins, sea bream, and mask charms."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
GOLD = ("brass", "#E0B43E")
RED = ("painted_metal", "#C9322B")
WHITE = ("ceramic", "#F2EFE6")


def build():
    parts = []
    # Vertical bamboo handle seated at z=0
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rake_handle", 34, 620), *PINE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_grip", 42, 120), *RED), z=0))

    # Fan-shaped rake head (480 mm wide)
    parts.append(s3d.at(s3d.material(s3d.box("rake_head_bar", 480, 28, 36), *PINE), z=600))
    for i in range(7):
        tx = -200 + i * 66
        parts.append(s3d.at(s3d.material(s3d.box(f"rake_tine_{i}", 24, 22, 180), *PINE), x=tx, z=420))

    # Gold coins, sea bream, and mask charms hanging from rake head
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_charm_1", 56, 14), *GOLD), x=-120, y=-20, z=520, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_charm_2", 56, 14), *GOLD), x=120, y=-20, z=520, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("taiko_drum_charm", 64), *RED), x=0, y=-24, z=500))
        parts.append(s3d.at(s3d.material(s3d.box("mask_charm", 54, 18, 64), *WHITE), x=-60, y=-24, z=440))

    return s3d.assembly("wf_jp_kumade_lucky_rake", *parts)
