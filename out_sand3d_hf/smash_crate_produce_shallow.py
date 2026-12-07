"""smash_crate_produce_shallow — 540x380x260 mm open-top slatted birch market produce crate.

Four triangular-feel birch corner posts, three pine bottom deck slats, and two tiers of
horizontal birch side/end slats (18 mm stock, 30 mm gaps) forming an airy orchard box.
Dynamic physics prop (4 kg).
"""
import sand3d as s3d

W, D, H = 540, 380, 260

BIRCH = ("birch", "#d8b98a")
PINE = ("pine", "#c9a06a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "deck_slat_1",
    "mass_kg": {"deck_slat_1": 4.0},
    "root_extras": {"propRole": "smash_crate_produce", "socketType": "prop", "contactDots": []},
}

TIERS = (60, 130, 200)  # slat bottoms; 40 tall, 30 gaps


def build():
    parts = []
    # corner posts
    for i, (xc, yc) in enumerate(((-250, -170), (250, -170), (-250, 170), (250, 170))):
        parts.append(s3d.material(s3d.at(s3d.box(f"corner_post_{i}", 40, 40, H), x=xc, y=yc, z=0), *BIRCH))
    # bottom deck slats plus a cross bearer tying them together
    for i, yc in enumerate((-130, 0, 130)):
        parts.append(s3d.material(s3d.at(s3d.box(f"deck_slat_{i}", 460, 100, 18), y=yc, z=0), *PINE))
    parts.append(s3d.material(s3d.at(s3d.box("deck_bearer", 60, 380, 18), z=18), *PINE))
    # long side slats (two tiers plus a top tier rail)
    for i, yc in enumerate((-177, 177)):
        for j, zc in enumerate(TIERS):
            parts.append(s3d.material(s3d.at(s3d.box(f"side_slat_{i}_{j}", 460, 18, 40), y=yc, z=zc), *BIRCH))
    # end slats
    for i, xc in enumerate((-257, 257)):
        for j, zc in enumerate(TIERS):
            parts.append(s3d.material(s3d.at(s3d.box(f"end_slat_{i}_{j}", 18, 300, 40), x=xc, z=zc), *BIRCH))
    return s3d.assembly("smash_crate_produce_shallow", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_crate_produce_shallow.glb")
