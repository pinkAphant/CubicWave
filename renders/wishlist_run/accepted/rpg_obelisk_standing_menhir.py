"""Mossy standing menhir with spiral groove and earth mound."""
import sand3d as s3d

ROCK = ("rock", "#7A7870")
MOSS = ("moss", "#467236")
SOIL = ("soil", "#524232")


def build():
    parts = []
    with s3d.facets(6):
        mound = s3d.at(s3d.cone("earth_mound_collar", 960, 180, d2=620), z=0)
        parts.append(s3d.material(mound, *SOIL))
        slab = s3d.at(s3d.chamfer(s3d.box("leaning_menhir_slab", 520, 360, 2020), 45), z=180, rx=-3)
        parts.append(s3d.material(slab, *ROCK))
        for i, (mx, my, mz, w, d, h) in enumerate([
            (-180, -150, 420, 180, 40, 260), (160, -150, 980, 200, 40, 300),
            (-150, 150, 620, 220, 40, 280), (170, 150, 1320, 180, 40, 240),
        ]):
            patch = s3d.at(s3d.box(f"moss_patch_{i}", w, d, h), x=mx, y=my, z=mz)
            parts.append(s3d.material(patch, *MOSS))
        for i in range(4):
            groove = s3d.at(s3d.box(f"spiral_groove_{i}", 340, 30, 34), y=-180, z=620 + i * 180)
            parts.append(s3d.material(groove, *SOIL))
    return s3d.assembly("rpg_obelisk_standing_menhir", *parts)
