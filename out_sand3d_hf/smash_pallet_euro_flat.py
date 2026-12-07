"""smash_pallet_euro_flat — 1200x800x144 mm standard Euro shipping pallet lying flat.

Three bottom pine runner boards, nine square oak spacer blocks, three transverse oak
stringer boards, and five longitudinal pine top deck planks with true forklift entry gaps.
Dynamic physics prop (22 kg).
"""
import sand3d as s3d

PINE = ("pine", "#c9a06a")
OAK = ("oak", "#9a7a4e")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "runner_1",
    "mass_kg": {"runner_1": 22.0},
    "root_extras": {"propRole": "smash_pallet", "socketType": "prop", "contactDots": []},
}


def build():
    parts = []
    # bottom runners (y direction spacing)
    for i, yc in enumerate((-345, 0, 345)):
        parts.append(s3d.material(s3d.at(s3d.box(f"runner_{i}", 1200, 110, 22), y=yc, z=0), *PINE))
    # nine spacer blocks
    n = 0
    for xc in (-545, 0, 545):
        for yc in (-345, 0, 345):
            parts.append(s3d.material(s3d.at(s3d.box(f"block_{n}", 110, 110, 78), x=xc, y=yc, z=22), *OAK))
            n += 1
    # transverse stringers
    for i, xc in enumerate((-545, 0, 545)):
        parts.append(s3d.material(s3d.at(s3d.box(f"stringer_{i}", 110, 800, 22), x=xc, z=100), *OAK))
    # top deck planks
    for i, yc in enumerate((-340, -170, 0, 170, 340)):
        parts.append(s3d.material(s3d.at(s3d.box(f"deck_plank_{i}", 1200, 120, 22), y=yc, z=122), *PINE))
    return s3d.assembly("smash_pallet_euro_flat", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_pallet_euro_flat.glb")
