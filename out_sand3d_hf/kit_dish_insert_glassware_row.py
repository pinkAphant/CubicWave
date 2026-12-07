"""Open-air pre-arranged interior shelf glassware insert cluster (420x240x216mm)."""
import sand3d as s3d

GLASS = ("glass", "#D4ECEF")
LINER = ("plastic", "#D8D4CA")


def make_tumbler(idx, tx, ty):
    outer = s3d.cone(f"tumbler_outer_{idx}", 68, 130, d2=80)
    inner = s3d.at(s3d.cone(f"tumbler_cut_{idx}", 48, 118, d2=60), x=0, y=0, z=14)
    return s3d.at(s3d.material(s3d.cut(outer, inner), *GLASS), x=tx, y=ty, z=4)


def make_goblet(idx, gx, gy):
    foot = s3d.at(s3d.cone(f"goblet_foot_{idx}", 72, 16, d2=26), x=gx, y=gy, z=4)
    stem = s3d.at(s3d.cylinder(f"goblet_stem_{idx}", 14, 92), x=gx, y=gy, z=20)
    bowl_outer = s3d.cone(f"goblet_bowl_outer_{idx}", 42, 104, d2=84)
    bowl_cut = s3d.at(s3d.cone(f"goblet_bowl_cut_{idx}", 22, 92, d2=64), x=0, y=0, z=14)
    bowl = s3d.at(s3d.cut(bowl_outer, bowl_cut), x=gx, y=gy, z=112)
    return [
        s3d.material(foot, *GLASS),
        s3d.material(stem, *GLASS),
        s3d.material(bowl, *GLASS),
    ]


def build():
    liner = s3d.at(
        s3d.material(s3d.box("shelf_liner_mat", 420, 240, 10), *LINER),
        x=0,
        y=0,
        z=0,
    )
    parts = [liner]
    with s3d.facets(8):
        for i, tx in enumerate([-165, -55, 55, 165]):
            parts.append(make_tumbler(i + 1, tx, -72))
        for i, gx in enumerate([-135, 0, 135]):
            parts.extend(make_goblet(i + 1, gx, 70))
    return s3d.assembly("kit_dish_insert_glassware_row", *parts)
