"""Round walnut freestanding floor cue and drink stand seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("floor_base", 340, 40), z=0)
        parts.append(s3d.material(base, *WALNUT))
        stem = s3d.at(s3d.cylinder("center_stem", 64, 560), z=40)
        parts.append(s3d.material(stem, *WALNUT))
        top = s3d.at(s3d.cylinder("top_disc", 300, 36), z=600)
        parts.append(s3d.material(top, *WALNUT))
        for i in range(6):
            cup = s3d.at(s3d.cylinder(f"brass_cup_{i}", 56, 44), x=105, y=0, z=636, rz=i * 60)
            parts.append(s3d.material(cup, *BRASS))
    return s3d.assembly("pool_cue_stand_floor", *parts)
