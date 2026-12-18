"""necklace_tower_tbar — 145x110x325 mm dual T-bar necklace stand.

Weighted concrete block base (145x110x24) with a central brass post carrying two
staggered horizontal hanging bars: the lower bar (140 mm) at z=200 and the upper
bar (100 mm) at z=300, both 12 mm thick.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#B8BCC2")
BRASS = ("brass", "#D6B04E")


def build():
    base = s3d.material(s3d.box("base_block", 145, 110, 24), *CONCRETE)
    post = s3d.at(s3d.material(s3d.box("center_post", 16, 16, 296), *BRASS), z=24)
    bar_low = s3d.at(s3d.material(s3d.box("lower_bar", 140, 12, 12), *BRASS), z=200)
    bar_high = s3d.at(s3d.material(s3d.box("upper_bar", 100, 12, 12), *BRASS), z=300)
    return s3d.assembly("necklace_tower_tbar", base, post, bar_low, bar_high)
