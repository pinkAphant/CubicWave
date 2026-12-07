"""smash_traffic_delineator_barrel — 620x620x1020 mm orange-and-white roadwork delineator drum.

Weighted 12-facet black rubber tire-ring base (d=620, z=0..90), stepped 10-facet barrel drum
(d=480..410, z=90..940) alternating orange plastic and white glossy reflective stripes, and a
molded top carry-handle tab with a yellow blinking light lens (z=940..1020).
Dynamic physics prop (12 kg).
"""
import sand3d as s3d

RUBBER = ("rubber", "#1c1c1e")
ORANGE = ("plastic", "#e8600f")
WHITE = ("glossy_plastic", "#f2f2ee")
LENS = ("light", "#ffd23f")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "barrel_base",
    "mass_kg": {"barrel_base": 12.0},
    "root_extras": {"propRole": "smash_traffic_drum", "socketType": "prop", "contactDots": []},
}

# (z0, z1, d0, d1, material) stepped drum segments
SEGMENTS = (
    (90, 280, 480, 464, ORANGE),
    (280, 420, 464, 452, WHITE),
    (420, 610, 452, 436, ORANGE),
    (610, 750, 436, 425, WHITE),
    (750, 940, 425, 410, ORANGE),
)


def build():
    with s3d.facets(12):
        base = s3d.material(s3d.at(s3d.cylinder("barrel_base", 620, 90), z=0), *RUBBER)
    parts = [base]
    with s3d.facets(10):
        for i, (z0, z1, d0, d1, mat) in enumerate(SEGMENTS):
            parts.append(s3d.material(
                s3d.at(s3d.cone(f"drum_seg_{i}", d0, z1 - z0, d2=d1), z=z0), *mat))
    parts.append(s3d.material(s3d.at(s3d.box("handle_tab", 50, 120, 50), z=940), *ORANGE))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("beacon_lens", 70, 30), z=990), *LENS))
    return s3d.assembly("smash_traffic_delineator_barrel", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_traffic_delineator_barrel.glb")
