"""C12 3000x3000x3600 mm covered Craftsman rambler front porch bay seated at z=0.

750 mm raised `pine` (#b88c5a) porch deck with piers, two front Craftsman columns
(`rock` #7c7972 lower pedestals z=750..1550 mm, tapered white `birch` #f3f0e8 upper
shafts z=1550..2675 mm), overhead header beam, and a gentle 3:12 charcoal
`painted_metal` (#373e45) standing-seam shed roof rising to z=3600 mm at the +Y
house edge.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 3600
DECK_H = 750
PIER_H = 200
RIM_T, RIM_H = 140, 510
DECK_T = 40
COL_X, COL_Y = 1100, -1200

DECK = ("pine", "#b88c5a")
RIM = ("pine", "#9d7649")
CONCRETE = ("concrete", "#8f8f8a")
ROCK = ("rock", "#7c7972")
BIRCH = ("birch", "#f3f0e8")
ROOF = ("painted_metal", "#373e45")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "rim_front",
    "mass_kg": {"rim_front": 780.0},
    "root_extras": {"propRole": "porch_roof_shed", "socketType": "tile", "contactDots": []},
}


def build():
    parts = []

    # --- raised porch deck (z = 0..750) ---
    for i, (px, py) in enumerate(((-1350, -1350), (1350, -1350),
                                  (1350, 1350), (-1350, 1350))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"pier_{i}", 300, 300, PIER_H), x=px, y=py, z=0), *CONCRETE))
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_front", W, RIM_T, RIM_H), y=-1500 + RIM_T / 2, z=PIER_H), *RIM))
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_back", W, RIM_T, RIM_H), y=1500 - RIM_T / 2, z=PIER_H), *RIM))
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rim_side_{'w' if sx < 0 else 'e'}", RIM_T, W - 2 * RIM_T, RIM_H),
                   x=sx * (1500 - RIM_T / 2), z=PIER_H), *RIM))
    for k in range(15):
        yc = -1400 + 200 * k
        parts.append(s3d.material(
            s3d.at(s3d.box(f"deck_plank_{k}", W, 186, DECK_T), y=yc, z=710), *DECK))

    # --- Craftsman columns at the front edge ---
    for sx in (-1, 1):
        tag = "w" if sx < 0 else "e"
        parts.append(s3d.material(
            s3d.at(s3d.box(f"column_pedestal_{tag}", 380, 380, 800),
                   x=sx * COL_X, y=COL_Y, z=DECK_H), *ROCK))
        with s3d.facets(12):
            shaft = s3d.cone(f"column_shaft_{tag}", 300, 1125, d2=220)
        parts.append(s3d.material(
            s3d.at(shaft, x=sx * COL_X, y=COL_Y, z=1550), *BIRCH))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"column_capital_{tag}", 340, 340, 50),
                   x=sx * COL_X, y=COL_Y, z=2675), *BIRCH))

    # --- header beam over the columns, z = 2725..2875 ---
    parts.append(s3d.material(
        s3d.at(s3d.box("header_beam", 2920, 200, 150), y=COL_Y, z=2725), *BIRCH))

    # --- house-side ledger at the +Y edge ---
    parts.append(s3d.material(
        s3d.at(s3d.box("house_ledger", 2920, 120, 130), y=1436, z=3430), *ROOF))

    # --- 3:12 standing-seam shed roof, top z=3580 at +Y edge, seams to z=3600 ---
    roof_prof = s3d.poly([(-1500, 2780), (1500, 3530), (1500, 3580), (-1500, 2830)])
    roof = s3d.extrude("shed_roof", roof_prof, W)
    parts.append(s3d.material(s3d.at(roof, rx=90, rz=90, x=-1500, y=0, z=0), *ROOF))
    seam_prof = s3d.poly([(-1500, 2830), (1500, 3580), (1500, 3600), (-1500, 2850)])
    for k in range(9):
        sx = -1400 + 350 * k
        seam = s3d.extrude(f"roof_seam_{k}", seam_prof, 24)
        parts.append(s3d.material(s3d.at(seam, rx=90, rz=90, x=sx - 12, y=0, z=0), *ROOF))

    return s3d.assembly("c12_porch_roof_shed_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_roof_shed_3x3.glb")
