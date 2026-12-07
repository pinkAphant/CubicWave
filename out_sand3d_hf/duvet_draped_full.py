"""Separate draped puffy comforter/duvet for a full bed with turned-down cuff."""
import sand3d as s3d

TERRA = ("fabric", "#9E5141")
CREAM = ("fabric", "#EFE9DF")

WIDTH = 1560
DEPTH = 1600
HEIGHT = 340


def build():
    parts = []
    # Hollow overhanging saddle shell: puffy top layer at z=255..320 + subtle box-stitch grid ribs to z=340
    top_slab = s3d.at(
        s3d.material(s3d.box("duvet_full_top", WIDTH, DEPTH, 65), *TERRA),
        z=255,
    )
    parts.append(top_slab)

    # Box-stitch baffle ribs on top (z=320..340)
    for rx in (-390, 0, 390):
        rib = s3d.at(
            s3d.material(s3d.box(f"duvet_baffle_x_{rx}", 320, DEPTH - 200, 20), *TERRA),
            x=rx,
            y=-80,
            z=320,
        )
        parts.append(rib)

    # Gently draping 40 mm side & foot skirts hanging to z=0
    skirt_l = s3d.at(s3d.material(s3d.box("duvet_skirt_left", 40, DEPTH, 255), *TERRA), x=-(WIDTH // 2 - 20), z=0)
    skirt_r = s3d.at(s3d.material(s3d.box("duvet_skirt_right", 40, DEPTH, 255), *TERRA), x=WIDTH // 2 - 20, z=0)
    skirt_f = s3d.at(s3d.material(s3d.box("duvet_skirt_foot", WIDTH - 80, 40, 255), *TERRA), y=-(DEPTH // 2 - 20), z=0)
    parts.extend([skirt_l, skirt_r, skirt_f])

    # Soft turned-down cream sheet fold along +Y
    cuff = s3d.at(
        s3d.material(s3d.box("duvet_cream_turn_cuff", WIDTH - 40, 240, 30), *CREAM),
        y=DEPTH // 2 - 140,
        z=310,
    )
    parts.append(cuff)

    return s3d.assembly("duvet_draped_full", *parts)
