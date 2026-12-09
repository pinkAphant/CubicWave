"""Twin-column bunker fallout air-filtration tower with hand-crank blower."""
import sand3d as s3d

SKID = ("steel", "#45494E")
BED = ("painted_metal", "#546046")
MANIFOLD = ("brushed_steel", "#969CA2")
CRANK = ("painted_metal", "#B83C28")


def build():
    parts = []
    # Skid base (950 x 950 x 80)
    skid = s3d.at(s3d.material(s3d.box("skid_base", 950, 950, 80), *SKID), z=0)
    parts.append(skid)

    # Twin upright charcoal-bed cylinders (d=360, h=1720)
    with s3d.facets(16):
        for side, cx in [("left", -240), ("right", 240)]:
            bed = s3d.at(s3d.material(s3d.cylinder(f"charcoal_bed_{side}", 360, 1720), *BED), x=cx, y=0, z=80)
            cap = s3d.at(s3d.material(s3d.cylinder(f"bed_cap_{side}", 380, 60), *MANIFOLD), x=cx, y=0, z=1800)
            parts.extend([bed, cap])

    # Overhead manifold pipes linking the two beds
    cross_pipe = s3d.at(s3d.material(s3d.box("manifold_cross_pipe", 480, 120, 120), *MANIFOLD), x=0, y=0, z=1860)
    out_pipe = s3d.at(s3d.material(s3d.box("manifold_outlet_pipe", 120, 480, 120), *MANIFOLD), x=0, y=0, z=1860)
    parts.extend([cross_pipe, out_pipe])

    # Hand-crank backup blower on front face
    blower = s3d.at(s3d.material(s3d.box("backup_blower_housing", 260, 160, 260), *SKID), x=0, y=-240, z=620)
    with s3d.facets(8):
        crank_arm = s3d.at(s3d.material(s3d.box("hand_crank_arm", 30, 30, 180), *CRANK), x=0, y=-330, z=680)
        crank_grip = s3d.at(s3d.material(s3d.cylinder("hand_crank_grip", 44, 90), *CRANK), x=0, y=-330, z=840, rx=90)
    parts.extend([blower, crank_arm, crank_grip])

    return s3d.assembly("hazmat_fallout_filter_tower", *parts)
