"""Harvest grass and wheat arrangement in a fluted brass floor urn."""
import sand3d as s3d

BRASS = ("brass", "#B88A38")
PINE = ("pine", "#CFA64E")
LEAF = ("leaf", "#C84A24")
CATTAIL = ("bark", "#6B4226")

WIDTH = 380
DEPTH = 380
HEIGHT = 1080


def build():
    parts = []
    with s3d.facets(10):
        # Fluted brass floor vase seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("urn_foot", 220, 40), *BRASS), z=0)
        belly = s3d.at(s3d.material(s3d.cylinder("urn_belly", 320, 320), *BRASS), z=40)
        neck = s3d.at(s3d.material(s3d.cylinder("urn_neck", 180, 120), *BRASS), z=360)
        rim = s3d.at(s3d.material(s3d.cylinder("urn_rim", 240, 40), *BRASS), z=480)
        parts.extend([base, belly, neck, rim])

    # Pine wheat stalks, leaf maple twigs, and cattails rising to z=1080
    with s3d.facets(6):
        for i, (sx, sy, sh) in enumerate([
            (-60, -40, 560), (50, -50, 520), (0, 60, 580),
            (-70, 50, 480), (70, 40, 500), (0, -70, 460)
        ]):
            stalk = s3d.at(s3d.material(s3d.cylinder(f"wheat_stalk_{i}", 16, sh), *PINE), x=sx, y=sy, z=480)
            head = s3d.at(s3d.material(s3d.cylinder(f"wheat_head_{i}", 36, 120), *PINE), x=sx, y=sy, z=480 + sh)
            parts.extend([stalk, head])

        for i, (sx, sy, sh) in enumerate([(-90, 0, 420), (90, 0, 440), (0, 90, 400)]):
            twig = s3d.at(s3d.material(s3d.cylinder(f"maple_twig_{i}", 14, sh), *LEAF), x=sx, y=sy, z=480)
            parts.append(twig)

        for i, (sx, sy, sh) in enumerate([(-40, 0, 520), (40, 20, 500)]):
            stem = s3d.at(s3d.material(s3d.cylinder(f"cattail_stem_{i}", 12, sh), *CATTAIL), x=sx, y=sy, z=480)
            head = s3d.at(s3d.material(s3d.cylinder(f"cattail_head_{i}", 32, 100), *CATTAIL), x=sx, y=sy, z=480 + sh)
            parts.extend([stem, head])

    return s3d.assembly("sd_wheat_sheaf_brass_urn_stalks", *parts)
