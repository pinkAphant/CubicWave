"""c12_stair_deck_wide_3x3: 2400mm wide exterior backyard timber deck staircase."""
import sand3d as s3d

PINE = ("pine", "#aa8152")
CONCRETE = ("concrete", "#b9b5aa")


def _stringer(name, x):
    pts = [(-1296, 20), (-943, 20), (1296, 1312), (1296, 1490)]
    for k in range(9, 0, -1):
        pts.append((-1296 + 260 * k, 146 + 150 * k))
        pts.append((-1296 + 260 * k, 146 + 150 * (k - 1)))
    pts.append((-1296, 146))
    sol = s3d.extrude(name, s3d.poly(pts), 60, both=True)
    return s3d.at(sol, x=x, rx=90, rz=90)


def build():
    parts = []

    for k in range(10):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k}", 2400, 260, 50), y=-1170 + 260 * k, z=100 + 150 * k),
            *PINE))

    parts.append(s3d.material(
        s3d.at(s3d.box("bottom_apron", 3000, 400, 140), y=-1300, z=0), *PINE))
    parts.append(s3d.material(
        s3d.at(s3d.box("top_apron", 2400, 200, 200), y=1400, z=1296), *PINE))

    for i, sx in enumerate((-900, -300, 300, 900)):
        parts.append(s3d.material(_stringer(f"stringer_{i}", sx), *PINE))

    # top apron support posts
    for i, px in enumerate((-1000, 1000)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"apron_post_{i}", 120, 120, 1260), x=px, y=1400, z=50), *PINE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"apron_pier_{i}", 300, 300, 60), x=px, y=1350, z=0), *CONCRETE))

    # side corner posts and horizontal rails
    for i, hx in enumerate((-1130, 1130)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"corner_post_low_{i}", 120, 120, 1290), x=hx, y=-1110, z=140), *PINE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"corner_post_high_{i}", 120, 120, 90), x=hx, y=1000, z=1340), *PINE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"side_rail_{i}", 82, 2200, 90), x=hx, y=0, z=1360), *PINE))
        for j, (py, pz, ph) in enumerate([(-150, 740, 690), (450, 1040, 390)]):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"rail_post_{i}_{j}", 90, 90, ph), x=hx, y=py, z=pz), *PINE))

    return s3d.assembly("c12_stair_deck_wide_3x3", *parts)
