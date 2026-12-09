"""Nature Rune Altar: gnarled root-twisted stump pedestal with leaf canopy and glowing tree-rune disc."""
import sand3d as s3d

BARK_MAT = ('bark', '#5C422C')
LEAF_MAT = ('leaf', '#328A3E')
ROCK_MAT = ('rock', '#7A7C74')
RUNE_MAT = ('light', '#42F568')


def build():
    parts = []
    with s3d.facets(8):
        # Gnarled root-twisted stump pedestal seated at z=0
        stump_base = s3d.at(s3d.cone("stump_root_base", 1080, 320, d2=620), z=0)
        stump_trunk = s3d.at(s3d.cone("stump_trunk", 620, 760, d2=480), z=320)
        parts.extend([
            s3d.material(stump_base, *BARK_MAT),
            s3d.material(stump_trunk, *BARK_MAT),
        ])

        # 4 root buttresses connecting stump to ground
        for i, (rx, ry, rz) in enumerate(((380, 0, 18), (-380, 0, -18), (0, 380, 18), (0, -380, -18))):
            root = s3d.at(s3d.box(f"root_buttress_{i}", 180, 180, 260), x=rx, y=ry, z=0, rz=rz)
            parts.append(s3d.material(root, *BARK_MAT))

        # Flat moss-covered rock table at z=1080..1180
        altar_table = s3d.at(s3d.chamfer(s3d.box("altar_table", 760, 620, 100), 16), z=1080)
        parts.append(s3d.material(altar_table, *ROCK_MAT))

        # Lush leaf canopy tendrils rising to z=1700
        for i, (cx, cy, ch) in enumerate(((-260, -180, 480), (260, -180, 520), (-240, 200, 560), (240, 200, 500), (0, 0, 620))):
            tendril = s3d.at(s3d.cone(f"canopy_tendril_{i}", 160, ch, d2=40), x=cx, y=cy, z=1180)
            parts.append(s3d.material(tendril, *LEAF_MAT))

        # Glowing tree-rune disc on front of altar table
        rune_disc = s3d.at(s3d.cylinder("nature_rune_disc", 260, 24), y=-316, z=1118, rx=90)
        parts.append(s3d.material(rune_disc, *RUNE_MAT))

    return s3d.assembly("rune_altar_nature_oak", *parts)
