"""Mithril barbarian horned helm with curved steel horns (440x300x500mm)."""
import sand3d as s3d

HELM_MAT = ('painted_metal', '#45588A')
TRIM_MAT = ('marble', '#DFD9CC')
STAND_MAT = ('steel', '#4E5664')


def build():
    parts = []
    with s3d.facets(20):
        # Turned armory helmet stand seated at z=0
        base = s3d.cone("stand_base", 220, 36, 170)
        stem = s3d.at(s3d.cylinder("stand_stem", 48, 170), z=36)
        cap = s3d.at(s3d.dome("stand_cap", 140, 48), z=206)
        parts.extend([s3d.material(base, *STAND_MAT), s3d.material(stem, *STAND_MAT), s3d.material(cap, *STAND_MAT)])
        dome = s3d.at(s3d.dome("helm_dome", 256, 150), z=275)
        rim = s3d.at(s3d.tube("helm_rim", 264, 236, 56), z=225)
        nasal = s3d.at(s3d.box("nasal_bar", 28, 22, 96), y=-128, z=165)
        parts.extend([s3d.material(dome, *HELM_MAT), s3d.material(rim, *HELM_MAT), s3d.material(nasal, *TRIM_MAT)])
        for i, sx in enumerate((-1, 1)):
            h1 = s3d.at(s3d.cone("horn_base_%d" % i, 56, 130, 34), x=sx * 118, z=320, ry=sx * 68)
            h2 = s3d.at(s3d.cone("horn_tip_%d" % i, 34, 110, 8), x=sx * 212, z=380, ry=sx * 24)
            parts.extend([s3d.material(h1, *TRIM_MAT), s3d.material(h2, *TRIM_MAT)])
    return s3d.assembly("helmet_mithril_horned", *parts)
