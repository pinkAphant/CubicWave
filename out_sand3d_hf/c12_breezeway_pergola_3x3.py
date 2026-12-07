"""C12 3000x3000x2750 mm open backyard timber pergola breezeway seated at z=0.

Four 150x150 mm `walnut` (#6d462a) posts on `steel` (#383d44) anchor shoes, twin
double carrier beams at z=2450 mm with decorative notched ends, and nine evenly
spaced 60x140 mm overhead `pine` (#b88752) shade rafters at z=2610..2750 mm.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 2750
POST = 150
POST_C = 1200
BEAM_Z = 2450
BEAM_H = 200

WALNUT = ("walnut", "#6d462a")
STEEL = ("steel", "#383d44")
PINE = ("pine", "#b88752")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "post_0",
    "mass_kg": {"post_0": 420.0},
    "root_extras": {"propRole": "pergola_bay", "socketType": "tile", "contactDots": []},
}


def build():
    parts = []

    # anchor shoes + posts
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        px, py = sx * POST_C, sy * POST_C
        parts.append(s3d.material(
            s3d.at(s3d.box(f"anchor_shoe_{i}", 220, 220, 100), x=px, y=py, z=0), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"post_{i}", POST, POST, BEAM_Z - 100), x=px, y=py, z=100), *WALNUT))

    # twin double carrier beams with notched ends, z = 2450..2650
    for sy in (-1, 1):
        for j, off in enumerate((-75, 75)):
            beam = s3d.at(s3d.box(f"carrier_beam_{sy}_{j}", W, 90, BEAM_H),
                          y=sy * POST_C + off, z=BEAM_Z)
            beam = s3d.cut(beam,
                           s3d.at(s3d.box("notch_w", 160, 120, 70), x=-1440,
                                  y=sy * POST_C + off, z=BEAM_Z),
                           s3d.at(s3d.box("notch_e", 160, 120, 70), x=1440,
                                  y=sy * POST_C + off, z=BEAM_Z))
            parts.append(s3d.material(beam, *WALNUT))

    # nine overhead shade rafters, z = 2610..2750
    for k in range(9):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"shade_rafter_{k}", 60, D, 140), x=-1200 + 300 * k, z=2610), *PINE))

    return s3d.assembly("c12_breezeway_pergola_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_breezeway_pergola_3x3.glb")
