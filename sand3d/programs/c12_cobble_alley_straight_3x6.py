"""Narrow back-alley cobble strip with central drainage trough and wheel curbs."""
import sand3d as s3d

MORTAR = ("rock", "#595855")
COBBLE = ("rock", "#67645f")
GRANITE = ("rock", "#87837b")
PIECE_META = {"colliderMode": "trimesh"}

# Sloped bed with a recessed central trough, cross-section in (x, z).
BED = [(-1150, 0), (1150, 0), (1150, 120), (300, 95), (0, 85),
       (-300, 95), (-1150, 120)]


def panel(name, pts_xz, y0, y1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts_xz), y1 - y0), rx=90, y=y1)
    return s3d.material(ob, *material)


def build():
    parts = [panel("alley_bed", BED, -3000, 3000, COBBLE)]
    for sign, tag in ((-1, "west"), (1, "east")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"{tag}_wheel_curb", 350, 6000, 140), x=sign * 1325),
            *GRANITE))
    # Wheel-path wear strips following the bed slope.
    for sign, tag in ((-1, "west"), (1, "east")):
        xa, xb = sign * 400, sign * 800
        za = 95 + (400 - 300) * 25 / 850
        zb = 95 + (800 - 300) * 25 / 850
        pts = [(xa, za - 2), (xb, zb - 2), (xb, zb + 8), (xa, za + 8)]
        if sign < 0:
            pts.reverse()
        parts.append(panel(f"{tag}_wear_strip", pts, -3000, 3000, MORTAR))
    return s3d.assembly("c12_cobble_alley_straight_3x6", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_alley_straight_3x6.glb")
