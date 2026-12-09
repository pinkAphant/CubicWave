"""Large circular wooden cat exercise running wheel on roller base."""
import sand3d as s3d

BIRCH = ("birch", "#D9BA8C")
FABRIC = ("fabric", "#585E66")
OAK = ("oak", "#9C6B3B")


def build():
    parts = []
    with s3d.facets(12):
        # 4-wheel oak cradle base seated at z=0
        for sx in (-420, 420):
            for sy in (-140, 140):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cradle_wheel_{sx}_{sy}", 64, 48), *OAK), x=sx, y=sy, z=32, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("cradle_base", 920, 320, 44), *OAK), z=64))
        # Twin birch support posts
        for sx in (-420, 420):
            parts.append(s3d.at(s3d.material(s3d.box(f"support_post_{sx}", 56, 56, 620), *BIRCH), x=sx, z=108))
        # Large circular wooden running wheel (outer dia 1120 mm, center z=660)
        parts.append(s3d.at(s3d.material(s3d.tube("wheel_outer_rim", 1120, 1020, 220), *BIRCH), y=110, z=660, rx=90))
        parts.append(s3d.at(s3d.material(s3d.tube("wheel_carpet_track", 1020, 960, 200), *FABRIC), y=100, z=660, rx=90))
        parts.append(s3d.at(s3d.material(s3d.tube("wheel_hub", 220, 80, 240), *OAK), y=120, z=660, rx=90))
        # 6 radial spokes connecting hub to outer rim
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"wheel_spoke_{i}", 24, 24, 440), *BIRCH), y=0, z=660, ry=i * 60))
    return s3d.assembly("pet_cat_wheel_exercise_wood", *parts)
