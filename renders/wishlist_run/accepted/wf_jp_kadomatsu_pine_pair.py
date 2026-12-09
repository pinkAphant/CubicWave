"""New Year kadomatsu triple-bamboo arrangement seated at z=0."""
import sand3d as s3d

STRAW = ("pine", "#C49B63")
BAMBOO = ("leaf", "#2A5832")
PINE = ("leaf", "#1E4628")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("straw_tub", 240, 220), *STRAW), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tub_rim", 260, 24), *STRAW), z=200))
    # Three diagonally cut bamboo stalks
    for i, (sx, sy, h) in enumerate([(-60, 0, 1060), (0, 40, 1280), (60, -20, 980)]):
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"bamboo_stalk_{i}", 48, h), *BAMBOO), x=sx, y=sy, z=200))
    # Pine boughs
    for i, (bx, by, bz) in enumerate([(-120, 0, 820), (120, 20, 920), (0, -100, 1040)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"pine_bough_{i}", 220, 140, 48), *PINE), x=bx, y=by, z=bz))
    return s3d.assembly("wf_jp_kadomatsu_pine_pair", *parts)
