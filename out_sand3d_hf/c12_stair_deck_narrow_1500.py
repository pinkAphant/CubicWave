"""c12_stair_deck_narrow_1500: compact 1200mm-clear exterior timber deck stair."""
import sand3d as s3d

PINE = ("pine", "#aa8152")
CONCRETE = ("concrete", "#b9b5aa")


def _stringer(name, x):
    pts = [(-1296, 20), (-943, 20), (1296, 1312), (1296, 1490)]
    for k in range(9, 0, -1):
        pts.append((-1296 + 260 * k, 140 + 150 * k))
        pts.append((-1296 + 260 * k, 140 + 150 * (k - 1)))
    pts.append((-1296, 140))
    sol = s3d.extrude(name, s3d.poly(pts), 60, both=True)
    return s3d.at(sol, x=x, rx=90, rz=90)


def build():
    parts = []

    for k in range(10):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k}", 1500, 260, 50), y=-1170 + 260 * k, z=100 + 150 * k),
            *PINE))

    for i, sx in enumerate((-540, 0, 540)):
        parts.append(s3d.material(_stringer(f"stringer_{i}", sx), *PINE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"footing_pad_{i}", 200, 200, 80), x=sx, y=-1150, z=0), *CONCRETE))

    # C12 upper deck hanger root at +Y
    parts.append(s3d.material(
        s3d.at(s3d.box("deck_hanger", 1480, 120, 90), y=1235, z=1390), *PINE))

    # twin outer handrails: sloped lower run + horizontal upper run
    for i, hx in enumerate((-655, 655)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rail_slope_{i}", 70, 860, 90), x=hx, y=-880, z=1200, rx=30), *PINE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rail_upper_{i}", 62, 1800, 90), x=hx, y=380, z=1360), *PINE))
    for i, hx in enumerate((-665, 665)):
        for j, (py, pz, ph) in enumerate([
                (-1200, 140, 885), (-600, 440, 931), (-300, 590, 850),
                (400, 1040, 400), (1000, 1340, 100)]):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"rail_post_{i}_{j}", 70, 70, ph), x=hx, y=py, z=pz), *PINE))

    return s3d.assembly("c12_stair_deck_narrow_1500", *parts)
