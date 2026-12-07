"""Adamantite barbute helm with Y-shaped face guard (290x310x490mm)."""
import sand3d as s3d

HELM_MAT = ('painted_metal', '#3E6B4C')
TRIM_MAT = ('brass', '#CFA848')
STAND_MAT = ('oak', '#6B492A')


def build():
    parts = []
    with s3d.facets(20):
        # Turned armory helmet stand seated at z=0
        base = s3d.cone("stand_base", 220, 36, 170)
        stem = s3d.at(s3d.cylinder("stand_stem", 48, 170), z=36)
        cap = s3d.at(s3d.dome("stand_cap", 140, 48), z=206)
        parts.extend([s3d.material(base, *STAND_MAT), s3d.material(stem, *STAND_MAT), s3d.material(cap, *STAND_MAT)])
        shell_raw = s3d.at(s3d.cylinder("helm_shell", 250, 160), z=160)
        visor_slit = s3d.at(s3d.box("visor_slit", 170, 90, 28), y=-110, z=255)
        shell = s3d.cut(shell_raw, visor_slit)
        dome = s3d.at(s3d.dome("helm_crown", 252, 130), z=320)
        ridge = s3d.at(s3d.box("crown_ridge", 26, 260, 42), z=425)
        visor = s3d.at(s3d.wedge("pointed_visor", 210, 74, 110), y=-146, z=175)
        parts.extend([s3d.material(shell, *HELM_MAT), s3d.material(dome, *HELM_MAT), s3d.material(ridge, *TRIM_MAT), s3d.material(visor, *HELM_MAT)])
    return s3d.assembly("helmet_adamant_barbute", *parts)
