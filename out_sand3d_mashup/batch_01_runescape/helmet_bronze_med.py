"""Bronze medium helm with nasal bar on oak display stand (280x300x460mm)."""
import sand3d as s3d

HELM_MAT = ('copper', '#9C6B3C')
TRIM_MAT = ('brass', '#CFA64C')
STAND_MAT = ('oak', '#6E4A2B')


def build():
    parts = []
    with s3d.facets(20):
        # Turned armory helmet stand seated at z=0
        base = s3d.cone("stand_base", 220, 36, 170)
        stem = s3d.at(s3d.cylinder("stand_stem", 48, 170), z=36)
        cap = s3d.at(s3d.dome("stand_cap", 140, 48), z=206)
        parts.extend([s3d.material(base, *STAND_MAT), s3d.material(stem, *STAND_MAT), s3d.material(cap, *STAND_MAT)])
        dome = s3d.at(s3d.dome("helm_dome", 250, 150), z=280)
        band = s3d.at(s3d.tube("helm_brow_band", 258, 232, 48), z=250)
        nasal = s3d.at(s3d.box("nasal_guard", 28, 22, 100), y=-124, z=185)
        parts.extend([s3d.material(dome, *HELM_MAT), s3d.material(band, *TRIM_MAT), s3d.material(nasal, *TRIM_MAT)])
        for i, sx in enumerate((-1, 1)):
            cheek = s3d.at(s3d.box("cheek_guard_%d" % i, 24, 96, 110), x=sx * 114, y=-24, z=170)
            parts.append(s3d.material(cheek, *HELM_MAT))
    return s3d.assembly("helmet_bronze_med", *parts)
