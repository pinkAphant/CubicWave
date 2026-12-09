"""Giant inflatable pineapple pool lounger with spiked green crown."""
import sand3d as s3d

GOLD = ("glossy_plastic", "#F4C824")
GREEN = ("plastic", "#4EB838")


def build():
    with s3d.facets(10):
        raft = s3d.loft(
            "pineapple_raft",
            s3d.at(s3d.ellipse(980, 1650), z=0),
            s3d.at(s3d.ellipse(980, 1650), z=120),
            s3d.at(s3d.ellipse(720, 1280), z=240),
            s3d.at(s3d.ellipse(360, 620), z=340),
        )
        raft = s3d.material(raft, *GOLD)

    leaves = []
    with s3d.facets(4):
        for i, (lx, ly, lh) in enumerate([
            (0, 0, 340),
            (-120, 80, 220),
            (120, 80, 220),
            (-80, -100, 200),
            (80, -100, 200),
        ]):
            leaf = s3d.cone(f"crown_leaf_{i}", 110, lh, d2=10)
            leaf = s3d.at(leaf, x=lx, y=ly, z=300)
            leaves.append(s3d.material(leaf, *GREEN))

    return s3d.assembly("sd_pool_flamingo_pineapple_giant_lounger", raft, *leaves)
