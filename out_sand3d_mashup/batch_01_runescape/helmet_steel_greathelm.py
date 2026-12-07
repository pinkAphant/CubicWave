"""Steel crusader greathelm with brass cross faceplate (300x310x510mm)."""
import sand3d as s3d

HELM_MAT = ('brushed_steel', '#8C95A3')
TRIM_MAT = ('brass', '#D6B148')
STAND_MAT = ('walnut', '#593C24')


def build():
    parts = []
    with s3d.facets(20):
        # Turned armory helmet stand seated at z=0
        base = s3d.cone("stand_base", 220, 36, 170)
        stem = s3d.at(s3d.cylinder("stand_stem", 48, 170), z=36)
        cap = s3d.at(s3d.dome("stand_cap", 140, 48), z=206)
        parts.extend([s3d.material(base, *STAND_MAT), s3d.material(stem, *STAND_MAT), s3d.material(cap, *STAND_MAT)])
        cyl_raw = s3d.at(s3d.cylinder("greathelm_body", 264, 280), z=165)
        slit = s3d.at(s3d.box("eye_slit", 190, 80, 24), y=-120, z=320)
        body = s3d.cut(cyl_raw, slit)
        top = s3d.at(s3d.cone("greathelm_top", 266, 46, 210), z=445)
        cross_v = s3d.at(s3d.box("face_cross_v", 32, 24, 240), y=-132, z=185)
        cross_h = s3d.at(s3d.box("face_cross_h", 210, 24, 32), y=-132, z=316)
        parts.extend([s3d.material(body, *HELM_MAT), s3d.material(top, *HELM_MAT), s3d.material(cross_v, *TRIM_MAT), s3d.material(cross_h, *TRIM_MAT)])
    return s3d.assembly("helmet_steel_greathelm", *parts)
