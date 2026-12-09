"""Crimson Dragon Med Helm 290x320x400 mm seated at z=0."""
import sand3d as s3d

HELM_MAT = ('painted_metal', '#a81c24')
TRIM_MAT = ('brass', '#e2b44c')
STEEL_MAT = ('brushed_steel', '#aeb5bc')


def build():
    parts = []
    with s3d.facets(10):
        dome = s3d.dome("helm_dome", 260, 160)
        parts.append(s3d.material(dome, *HELM_MAT))
        parts.append(s3d.at(s3d.material(s3d.torus("helm_brow_band", 264, 22), *TRIM_MAT), z=145))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_guard", 240, 110), *HELM_MAT), z=0))
    # Sweeping side-fin ears
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.wedge(f"fin_ear_{sx}", 42, 120, 110), *TRIM_MAT), x=sx * 124, z=150, ry=sx * -22))
    # Central ridge crest
    parts.append(s3d.at(s3d.material(s3d.box("ridge_crest", 26, 220, 48), *TRIM_MAT), z=240))
    parts.append(s3d.at(s3d.material(s3d.wedge("crest_front", 26, 60, 90), *TRIM_MAT), y=-110, z=190))
    return s3d.assembly("rpg_helm_dragon_med", *parts)
