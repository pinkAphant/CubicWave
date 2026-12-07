"""Draynor witch bubbling green potion cauldron over log fire (780x780x780mm)."""
import sand3d as s3d

POT_MAT = ('steel', '#25282C')
BREW_MAT = ('light', '#45F058')
STAND_MAT = ('bark', '#543B25')
FIRE_MAT = ('light', '#FF5C1A')


def build():
    parts = []
    with s3d.facets(20):
        for i in range(4):
            log = s3d.at(s3d.cylinder("fire_log_%d" % i, 78, 560), x=-280, z=38, ry=90, rz=i * 45)
            parts.append(s3d.material(log, *STAND_MAT))
        for i, ang in enumerate((0, 120, 240)):
            fl = s3d.at(s3d.cone("fire_flame_%d" % i, 120, 220, 0), x=0, y=100, z=60, rz=ang)
            parts.append(s3d.material(fl, *FIRE_MAT))
        for i, ang in enumerate((0, 120, 240)):
            leg = s3d.at(s3d.cylinder("pot_leg_%d" % i, 54, 270), x=0, y=240, z=0, rz=ang)
            parts.append(s3d.material(leg, *POT_MAT))
        # Hollowed spherical cauldron belly with flared rim and bubbling liquid
        belly_raw = s3d.at(s3d.sphere("cauldron_belly", 640), z=240)
        top_cut = s3d.at(s3d.box("cauldron_top_cut", 700, 700, 300), z=680)
        inner_cut = s3d.at(s3d.sphere("cauldron_inner", 540), z=300)
        pot = s3d.cut(belly_raw, top_cut, inner_cut)
        rim = s3d.at(s3d.torus("cauldron_rim", 570, 56), z=670)
        brew = s3d.at(s3d.cylinder("brew_surface", 520, 120), z=530)
        parts.extend([s3d.material(pot, *POT_MAT), s3d.material(rim, *POT_MAT), s3d.material(brew, *BREW_MAT)])
        for i, (bx, by, bd) in enumerate(((-90, -40, 68), (70, 60, 54), (10, -80, 48))):
            bub = s3d.at(s3d.sphere("brew_bubble_%d" % i, bd), x=bx, y=by, z=640)
            parts.append(s3d.material(bub, *BREW_MAT))
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_ring_%d" % i, 110, 22), x=sx * 320, z=580, ry=90)
            parts.append(s3d.material(hdl, *POT_MAT))
    return s3d.assembly("cauldron_draynor_witch", *parts)
