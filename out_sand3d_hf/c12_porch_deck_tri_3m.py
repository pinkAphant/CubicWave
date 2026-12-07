"""C12 exact 3000 mm equilateral-triangle wrap-around deck corner bay seated at z=0.

Exact depth 1500*sqrt(3) = 2598.076 mm. Three corner `concrete` (#8f8f8a) piers,
`pine` (#9d7649) triangular rim frame with a recessed lattice skirt, and a flush
`pine` (#b88c5a) deck surface at z=750 mm for 30/60-degree gazebo and wrap-around
deck extensions. Vertices: (-1500, 0), (1500, 0), (0, 2598).
"""
import sand3d as s3d

W, D, H = 3000, 2598, 750
RIM_H = 510
DECK_T = 40

CONCRETE = ("concrete", "#8f8f8a")
RIM = ("pine", "#9d7649")
DECK = ("pine", "#b88c5a")
BIRCH = ("birch", "#e8e4da")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "rim_beam_0",
    "mass_kg": {"rim_beam_0": 210.0},
    "root_extras": {"propRole": "porch_deck_tri", "socketType": "tile", "contactDots": []},
}


def build():
    parts = []

    # corner piers
    for i, (px, py, ps) in enumerate(((-1330, 150, 300), (1330, 150, 300), (0, 2320, 180))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"pier_{i}", ps, ps, 200), x=px, y=py, z=0), *CONCRETE))

    # triangular rim frame (mitered trapezoid beams joined as one timber ring), z = 200..710
    rim_profiles = [
        [(-1500, 0), (1500, 0), (1257, 140), (-1257, 140)],
        [(-1500, 0), (-1257, 140), (0, 2318), (0, 2598)],
        [(1500, 0), (0, 2598), (0, 2318), (1257, 140)],
    ]
    beams = [s3d.extrude(f"rim_beam_{i}", s3d.poly(pts), RIM_H)
             for i, pts in enumerate(rim_profiles)]
    rim = s3d.join(beams[0], *beams[1:])
    parts.append(s3d.material(s3d.at(rim, z=200), *RIM))

    # recessed lattice skirt behind the front rim face
    for zc, nm in ((250, "rail_bot"), (610, "rail_top")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"skirt_{nm}", 2600, 60, 50), x=0, y=170, z=zc), *BIRCH))
    for k in range(6):
        cx = -1200 + 400 * k
        for sgn in (1, -1):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"skirt_slat_{k}_{'a' if sgn > 0 else 'b'}", 25, 20, 520),
                       x=cx - 184 * sgn, y=180 + 8 * sgn, z=271, ry=45 * sgn), *BIRCH))

    # flush deck surface: rows along X clipped to the triangle by length
    for k in range(13):
        yc = 100 + 200 * k
        length = int(3000 * (2598 - yc) / 2598) // 2 * 2
        if length < 60:
            continue
        parts.append(s3d.material(
            s3d.at(s3d.box(f"deck_row_{k}", length, 186, DECK_T), x=0, y=yc, z=710), *DECK))

    return s3d.assembly("c12_porch_deck_tri_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_deck_tri_3m.glb")
