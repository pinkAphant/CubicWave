"""Giant inflatable pineapple pool lounger with spiked green crown."""
import sand3d as s3d

GOLD = ("glossy_plastic", "#F4C824")
GREEN = ("plastic", "#4EB838")


def build():
    with s3d.facets(10):
        raft = s3d.at(s3d.material(s3d.sphere("pineapple_raft", 980), *GOLD), z=-640)
        raft = s3d.cut(raft, s3d.at(s3d.box("raft_trim", 1200, 1200, 1200), z=340))
        parts = [raft]
        for i, (lx, ly, h) in enumerate(((-120, 0, 220), (0, 0, 340), (120, 0, 220), (0, -120, 220), (0, 120, 220))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"crown_leaf_{i}", 110, h, d2=20), *GREEN), x=lx, y=ly, z=300))
    return s3d.assembly("sd_pool_flamingo_pineapple_giant_lounger", *parts)
