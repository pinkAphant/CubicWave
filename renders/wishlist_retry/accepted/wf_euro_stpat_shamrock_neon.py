"""Emerald-green neon shamrock wall sign with painted metal backing plate."""
import sand3d as s3d

METAL = ("painted_metal", "#1B1D22")
NEON = ("light", "#22E05A")

WIDTH = 680
DEPTH = 80
HEIGHT = 680


def build():
    parts = []
    # Painted metal backing plate seated at z=0
    plate = s3d.at(
        s3d.material(s3d.box("shamrock_backing_plate", 680, 24, 680), *METAL),
        y=28,
        z=0,
    )
    parts.append(plate)

    # Glowing neon shamrock: 3 heart-shaped leaflets + stem
    with s3d.facets(8):
        # Left leaflet (x=-140, z=420)
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_leaf_l", 220), *NEON), x=-140, y=-12, z=420))
        # Right leaflet (x=+140, z=420)
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_leaf_r", 220), *NEON), x=140, y=-12, z=420))
        # Top leaflet (x=0, z=520)
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_leaf_t", 220), *NEON), x=0, y=-12, z=520))
        # Center heart junction
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_center", 180), *NEON), x=0, y=-12, z=340))
        # Curved stem
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_stem", 28, 260), *NEON), x=0, y=-12, z=80))
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_stem_foot", 44), *NEON), x=0, y=-12, z=60))

    return s3d.assembly("wf_euro_stpat_shamrock_neon", *parts)
