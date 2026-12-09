"""necklace_tower_tbar — 145x110x325 mm dual T-bar necklace stand.

Weighted concrete block base with two staggered brass horizontal hanging bars.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#B8BCC2")
BRASS = ("brass", "#D6B04E")


def build():
    base = s3d.at(s3d.material(s3d.box("tbar_base", 145, 110, 24), *CONCRETE), z=0)

    post = s3d.at(s3d.material(s3d.box("tbar_post", 16, 16, 301), *BRASS), z=24)

    bar_low = s3d.at(s3d.material(s3d.box("tbar_bar_low", 145, 12, 12), *BRASS), z=180)
    bar_high = s3d.at(s3d.material(s3d.box("tbar_bar_high", 110, 12, 12), *BRASS), z=313)

    return s3d.assembly("necklace_tower_tbar", base, post, bar_low, bar_high)
