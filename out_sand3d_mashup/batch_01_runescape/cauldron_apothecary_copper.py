"""Varrock apothecary hammered copper alembic cauldron (760x760x820mm)."""
import sand3d as s3d

POT_MAT = ('copper', '#B86B3E')
BREW_MAT = ('water', '#3AC4E0')
STAND_MAT = ('brass', '#D4AC4A')
FIRE_MAT = ('light', '#64E6FF')


def build():
    parts = []
    with s3d.facets(20):
        for i, ang in enumerate((0, 120, 240)):
            leg = s3d.at(s3d.cone("cauldron_foot_%d" % i, 86, 150, 56), x=0, y=220, z=0, rz=ang)
            parts.append(s3d.material(leg, *POT_MAT))
        # Hollowed spherical cauldron belly with flared rim and bubbling liquid
        belly_raw = s3d.at(s3d.sphere("cauldron_belly", 640), z=120)
        top_cut = s3d.at(s3d.box("cauldron_top_cut", 700, 700, 300), z=560)
        inner_cut = s3d.at(s3d.sphere("cauldron_inner", 540), z=180)
        pot = s3d.cut(belly_raw, top_cut, inner_cut)
        rim = s3d.at(s3d.torus("cauldron_rim", 570, 56), z=550)
        brew = s3d.at(s3d.cylinder("brew_surface", 520, 120), z=410)
        parts.extend([s3d.material(pot, *POT_MAT), s3d.material(rim, *POT_MAT), s3d.material(brew, *BREW_MAT)])
        for i, (bx, by, bd) in enumerate(((-90, -40, 68), (70, 60, 54), (10, -80, 48))):
            bub = s3d.at(s3d.sphere("brew_bubble_%d" % i, bd), x=bx, y=by, z=520)
            parts.append(s3d.material(bub, *BREW_MAT))
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_ring_%d" % i, 110, 22), x=sx * 320, z=460, ry=90)
            parts.append(s3d.material(hdl, *POT_MAT))
    return s3d.assembly("cauldron_apothecary_copper", *parts)
