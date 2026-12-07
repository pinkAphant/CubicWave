"""C12 3000x3000x3750 mm open covered house-to-garage breezeway bay seated at z=0.

200 mm broom-finished `concrete` (#969691) walkway slab, four 150x150 mm `walnut`
(#644127) corner posts with diagonal knee braces, fully open walk-through sides
(no walls or doors), and a symmetric 6:12 charcoal `painted_metal` (#373e45)
transverse gabled canopy roof with its ridge at z=3750 mm.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 3750
SLAB_T = 200
POST = 150
POST_C = 1375

CONCRETE = ("concrete", "#969691")
WALNUT = ("walnut", "#644127")
ROOF = ("painted_metal", "#373e45")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "walkway_slab",
    "mass_kg": {"walkway_slab": 900.0},
    "root_extras": {"propRole": "breezeway_bay", "socketType": "tile", "contactDots": []},
}


def build():
    parts = []
    parts.append(s3d.material(
        s3d.at(s3d.box("walkway_slab", W, D, SLAB_T), z=0), *CONCRETE))

    # four corner posts rising into the roof, z = 200..3200
    for sx in (-1, 1):
        for sy in (-1, 1):
            tag = f"{'w' if sx < 0 else 'e'}_{'s' if sy < 0 else 'n'}"
            parts.append(s3d.material(
                s3d.at(s3d.box(f"post_{tag}", POST, POST, 3000),
                       x=sx * POST_C, y=sy * POST_C, z=SLAB_T), *WALNUT))
            # diagonal knee brace tying post to carrier beam (XZ plane)
            parts.append(s3d.material(
                s3d.at(s3d.box(f"knee_brace_{tag}", 60, 60, 500),
                       x=sx * 1377, y=sy * POST_C, z=2723, ry=-45 * sx), *WALNUT))

    # twin carrier beams, z = 3048..3168
    for sy in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"carrier_beam_{'s' if sy < 0 else 'n'}", 2920, 170, 120),
                   y=sy * POST_C, z=3048), *WALNUT))

    # symmetric gabled canopy: eaves z=3120 at y=+-1500, ridge z=3750 along X
    gable = s3d.poly([(-1500, 3180), (0, 3750), (1500, 3180),
                      (1500, 3120), (0, 3690), (-1500, 3120)])
    roof = s3d.extrude("gable_roof", gable, W)
    parts.append(s3d.material(s3d.at(roof, rx=90, rz=90, x=-1500, y=0, z=0), *ROOF))

    return s3d.assembly("c12_breezeway_open_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_breezeway_open_3x3.glb")
