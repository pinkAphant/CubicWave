"""Taverley herblore tripod cauldron with bubbling cyan brew (960x960x1340mm)."""
import sand3d as s3d

POT_MAT = ('steel', '#30353D')
BREW_MAT = ('light', '#3BE0C8')
STAND_MAT = ('oak', '#6E4A2C')
FIRE_MAT = ('light', '#FF6820')


def build():
    parts = []
    with s3d.facets(20):
        for i, ang in enumerate((0, 120, 240)):
            pole = s3d.at(s3d.cylinder("tripod_pole_%d" % i, 44, 1330), x=0, y=420, z=10, rx=-18, rz=ang)
            parts.append(s3d.material(pole, *STAND_MAT))
        chain = s3d.at(s3d.cylinder("hanger_chain", 24, 740), z=600)
        parts.append(s3d.material(chain, *POT_MAT))
        ember = s3d.at(s3d.cylinder("tripod_fire", 420, 90), z=0)
        parts.append(s3d.material(ember, *FIRE_MAT))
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
    return s3d.assembly("cauldron_herblore_tripod", *parts)
