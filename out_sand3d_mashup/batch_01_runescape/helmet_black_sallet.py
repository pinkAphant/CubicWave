"""Black Knight visored sallet helm with crimson crest plume (300x340x520mm)."""
import sand3d as s3d

HELM_MAT = ('painted_metal', '#26282E')
TRIM_MAT = ('velvet', '#A6242C')
STAND_MAT = ('steel', '#454A54')


def build():
    parts = []
    with s3d.facets(20):
        # Turned armory helmet stand seated at z=0
        base = s3d.cone("stand_base", 220, 36, 170)
        stem = s3d.at(s3d.cylinder("stand_stem", 48, 170), z=36)
        cap = s3d.at(s3d.dome("stand_cap", 140, 48), z=206)
        parts.extend([s3d.material(base, *STAND_MAT), s3d.material(stem, *STAND_MAT), s3d.material(cap, *STAND_MAT)])
        shell_raw = s3d.at(s3d.cylinder("helm_shell", 252, 165), z=165)
        slit = s3d.at(s3d.box("eye_slit", 175, 80, 26), y=-114, z=260)
        shell = s3d.cut(shell_raw, slit)
        dome = s3d.at(s3d.dome("helm_dome", 254, 130), z=330)
        plume_base = s3d.at(s3d.box("plume_holder", 34, 170, 38), z=445)
        plume = s3d.at(s3d.chamfer(s3d.box("crest_plume", 46, 250, 96), 16), y=24, z=470)
        parts.extend([s3d.material(shell, *HELM_MAT), s3d.material(dome, *HELM_MAT), s3d.material(plume_base, *TRIM_MAT), s3d.material(plume, *TRIM_MAT)])
    return s3d.assembly("helmet_black_sallet", *parts)
