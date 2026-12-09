"""Nowruz Persian New Year Haft-Sin mirror & offering table seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
SILK = ("fabric", "#1F8A8C")
BRASS = ("brass", "#D8A84E")
EGG_A = ("painted_metal", "#C93B3B")
EGG_B = ("painted_metal", "#3B78C9")
GLASS = ("glass", "#D8EEF2")
WATER = ("water", "#48A8C8")
GRASS = ("leaf", "#4CAF50")


def build():
    parts = []
    # Walnut table seated at z=0
    for sx in (-480, 480):
        for sy in (-290, 290):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 56, 56, 740), *WALNUT), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1100, 740, 44), *WALNUT), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("silk_runner", 1020, 660, 16), *SILK), z=784))

    # Brass mirror on stand
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mirror_base", 140, 24), *BRASS), x=-320, y=60, z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mirror_disc", 220, 18), *BRASS), x=-320, y=60, z=920, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mirror_glass", 180, 22), *GLASS), x=-320, y=50, z=920, rx=90))

        # Goldfish bowl
        parts.append(s3d.at(s3d.material(s3d.cylinder("fish_bowl", 220, 180), *GLASS), x=280, y=40, z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bowl_water", 196, 130), *WATER), x=280, y=40, z=806))

        # Painted eggs & wheatgrass dish
        for i, ex in enumerate((-80, -20, 40, 100)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"egg_{i}", 44), *(EGG_A if i % 2 == 0 else EGG_B)), x=ex, y=-180, z=800))
        parts.append(s3d.at(s3d.material(s3d.box("wheat_dish", 180, 110, 36), *BRASS), x=340, y=-180, z=800))
        parts.append(s3d.at(s3d.material(s3d.box("wheat_grass", 150, 80, 90), *GRASS), x=340, y=-180, z=836))

    return s3d.assembly("wf_persian_haft_sin_table", *parts)
