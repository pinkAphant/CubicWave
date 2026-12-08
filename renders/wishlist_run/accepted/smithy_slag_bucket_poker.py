"""Forge Slag Bucket & Poker Rack 520x480x780 mm seated at z=0: riveted steel ash bucket filled with rock clinkers beside an iron hook stand holding two pokers."""
import sand3d as s3d

STEEL = ("steel", "#343840")
ROCK = ("rock", "#2C2828")
IRON = ("steel", "#2A2D32")


def build():
    parts = []
    with s3d.facets(10):
        # riveted ash bucket (hollowed)
        bucket = s3d.at(s3d.material(s3d.cylinder("ash_bucket", 340, 320), *STEEL), x=-90, z=0)
        cavity = s3d.at(s3d.cylinder("bucket_cavity", 300, 300), x=-90, z=40)
        parts.append(s3d.cut(bucket, cavity))
        # clinker fill mound
        parts.append(s3d.at(s3d.material(s3d.dome("clinker_mound", 300, 90), *ROCK), x=-90, z=280))
        # bucket rim band + rivets
        parts.append(s3d.at(s3d.material(s3d.torus("bucket_rim", 340, 24), *STEEL), x=-90, z=308))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"bucket_rivet_{i}", 26, 26, 26), *STEEL),
                                x=-90 + 165, y=-120 + i * 80, z=150))
        # poker hook stand
        parts.append(s3d.at(s3d.material(s3d.box("hook_stand_base", 120, 120, 30), *IRON), x=190, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("hook_stand_post", 40, 40, 750), *IRON), x=190, z=30))
        parts.append(s3d.at(s3d.material(s3d.box("hook_stand_arm", 120, 30, 30), *IRON), x=190, z=750))
        # two pokers leaning on the stand
        for i, px in enumerate((150, 230)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"poker_{i}", 20, 700), *IRON), x=px, y=-20, z=20, rx=8))
            parts.append(s3d.at(s3d.material(s3d.box(f"poker_hook_{i}", 60, 20, 20), *IRON), x=px, y=75, z=700))
    return s3d.assembly("smithy_slag_bucket_poker", *parts)
