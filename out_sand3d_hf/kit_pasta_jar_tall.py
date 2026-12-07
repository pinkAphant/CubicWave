"""Tall glass pasta canister with spaghetti and hinged lid 110x110x280 mm."""
import sand3d as s3d

GLASS = ("glass", "#D6ECEF")
PASTA = ("birch", "#E6C46A")
RUBBER = ("rubber", "#E0632C")


def build():
    parts = []
    with s3d.facets(12):
        jar = s3d.material(s3d.cylinder("glass_canister_jar", 110, 240), *GLASS)
        jar = s3d.at(jar, z=0)
        parts.append(jar)
        # orange rubber gasket collar around the jar mouth
        gasket = s3d.material(s3d.tube("orange_gasket_collar", 112, 100, 14), *RUBBER)
        gasket = s3d.at(gasket, z=240)
        parts.append(gasket)
    # chunky spaghetti bundle: touching strands rising into the gasket
    with s3d.facets(6):
        for i in range(5):
            sx = -45 + i * 8
            sp = s3d.material(s3d.cylinder("spaghetti_%d" % i, 10, 246), *PASTA)
            sp = s3d.at(sp, x=sx, y=0, z=4)
            parts.append(sp)
    with s3d.facets(8):
        # lid skirt + domed glass cap grouped on the hinge
        skirt = s3d.material(s3d.cylinder("lid_skirt", 104, 10), *GLASS)
        skirt = s3d.at(skirt, z=246)
        dome = s3d.material(s3d.dome("bail_lid_glass_dome", 112, 26), *GLASS)
        dome = s3d.at(dome, z=254)
        leaf = s3d.group("lid_leaf", skirt, dome)
        parts.append(leaf)
        # rubber latch tab on the dome front
        latch = s3d.material(s3d.box("lid_rubber_latch", 20, 8, 26), *RUBBER)
        latch = s3d.at(latch, y=-52, z=252)
        parts.append(latch)
    s3d.joint("lid_hinge", leaf, on=s3d.bbox(jar, "-Y+Z"), kind="revolute", axis="X", range=(0, 110))
    return s3d.assembly("kit_pasta_jar_tall", *parts)
