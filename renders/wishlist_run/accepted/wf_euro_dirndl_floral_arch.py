"""Bavarian pine-and-ribbon festival archway with spruce boughs and alpine flowers."""
import sand3d as s3d

PINE = ("pine", "#9C6B3B")
SPRUCE = ("leaf", "#2A5832")
RIBBON = ("fabric", "#3B78C2")
WHITE = ("fabric", "#F2F2EC")
FLOWER = ("glossy_plastic", "#D84A7A")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    # Twin timber posts seated at z=0
    for side, sx in (("left", -1), ("right", 1)):
        post = s3d.at(s3d.box(f"timber_post_{side}", 140, 140, 2080), x=sx * 1030, z=0)
        parts.append(s3d.material(post, *PINE))
        # Spruce boughs wrapped around posts
        for bz in (320, 760, 1200, 1640):
            bough = s3d.at(s3d.box(f"spruce_bough_{side}_{bz}", 220, 220, 120), x=sx * 1030, z=bz)
            parts.append(s3d.material(bough, *SPRUCE))
        # Blue-white ribbons tied to posts
        for rz in (540, 1420):
            ribbon = s3d.at(s3d.box(f"post_ribbon_{side}_{rz}", 164, 164, 48), x=sx * 1030, z=rz)
            parts.append(s3d.material(ribbon, *RIBBON))

    # Overhead timber lintel beam
    lintel = s3d.at(s3d.box("timber_lintel", 2200, 160, 150), z=2080)
    parts.append(s3d.material(lintel, *PINE))

    # Spruce garland draped across lintel
    garland = s3d.at(s3d.box("spruce_garland", 2080, 200, 110), z=2230)
    parts.append(s3d.material(garland, *SPRUCE))

    # Blue-white ribbon bows along lintel
    for i, bx in enumerate((-720, -240, 240, 720)):
        bow = s3d.at(s3d.box(f"lintel_ribbon_bow_{i}", 120, 180, 60), x=bx, z=2190)
        parts.append(s3d.material(bow, *(RIBBON if i % 2 == 0 else WHITE)))

    # Alpine flower accents on top of arch
    with s3d.facets(6):
        for i, fx in enumerate((-600, -200, 200, 600)):
            bloom = s3d.at(s3d.sphere(f"alpine_bloom_{i}", 90), x=fx, z=2260)
            parts.append(s3d.material(bloom, *FLOWER))

    return s3d.assembly("wf_euro_dirndl_floral_arch", *parts)
