"""Woven wicker cornucopia overflowing with autumn harvest."""
import sand3d as s3d

WICKER = ("oak", "#b5895a")
OAK = ("oak", "#b45309")
PUMPKIN = ("plastic", "#ea580c")
CORN = ("plastic", "#facc15")
GRAPE = ("plastic", "#7c3aed")


def build():
    parts = []
    with s3d.facets(8):
        # Curved spiral woven wicker horn (420 x 240 x 220 mm)
        for i in range(6):
            t = i / 5.0
            bx = -190 + int(t * 340)
            by = -90 + int(t * 120)
            bz = 10 + int(t * 140)
            d = 48 + int(t * 110)
            parts.append(s3d.at(s3d.material(s3d.sphere(f"horn_spiral_{i}", d), *WICKER), x=bx, y=by, z=bz))

        # Overflowing autumn harvest at z=0
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_pumpkin_1", 96), *PUMPKIN), x=-120, y=-60, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_pumpkin_2", 84), *PUMPKIN), x=10, y=-70, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_pumpkin_3", 76), *PUMPKIN), x=130, y=-40, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("corn_ear_1", 42, 130), *CORN), x=-40, y=20, z=40, ry=65))
        parts.append(s3d.at(s3d.material(s3d.cylinder("corn_ear_2", 42, 130), *CORN), x=60, y=30, z=50, ry=75))
        parts.append(s3d.at(s3d.material(s3d.sphere("grape_cluster", 72), *GRAPE), x=160, y=20, z=20))
        parts.append(s3d.at(s3d.material(s3d.box("maple_leaf_1", 56, 56, 10), *OAK), x=-160, y=40, z=10, rz=25))
        parts.append(s3d.at(s3d.material(s3d.box("maple_leaf_2", 56, 56, 10), *OAK), x=180, y=-60, z=0, rz=-30))

    return s3d.assembly("thx_cornucopia_overflowing", *parts)
