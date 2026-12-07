"""Helm of Neitiznot with sculpted white swan wings (460x310x530mm)."""
import sand3d as s3d

HELM_MAT = ('brushed_steel', '#98A2B0')
TRIM_MAT = ('marble', '#ECEEF2')
STAND_MAT = ('brass', '#D9B44C')


def build():
    parts = []
    with s3d.facets(20):
        # Turned armory helmet stand seated at z=0
        base = s3d.cone("stand_base", 220, 36, 170)
        stem = s3d.at(s3d.cylinder("stand_stem", 48, 170), z=36)
        cap = s3d.at(s3d.dome("stand_cap", 140, 48), z=206)
        parts.extend([s3d.material(base, *STAND_MAT), s3d.material(stem, *STAND_MAT), s3d.material(cap, *STAND_MAT)])
        dome = s3d.at(s3d.dome("helm_dome", 256, 150), z=275)
        rim = s3d.at(s3d.tube("helm_rim", 266, 236, 58), z=225)
        crown_bar = s3d.at(s3d.box("crown_trim", 28, 260, 28), z=415)
        parts.extend([s3d.material(dome, *HELM_MAT), s3d.material(rim, *HELM_MAT), s3d.material(crown_bar, *STAND_MAT)])
        for i, sx in enumerate((-1, 1)):
            for j in range(3):
                feather = s3d.at(s3d.box("wing_%d_%d" % (i, j), 120 - j * 20, 22, 42), x=sx * (145 + j * 14), y=20 + j * 16, z=320 + j * 44, ry=-sx * (24 + j * 12))
                parts.append(s3d.material(feather, *TRIM_MAT))
    return s3d.assembly("helmet_neitiznot_winged", *parts)
