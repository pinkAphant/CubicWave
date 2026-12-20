"""Armored armadillo-dragon alebrije seated at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#F5C518")
CRIMSON = ("painted_metal", "#C92424")
TEAL = ("painted_metal", "#18A89B")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    with s3d.facets(12):
        for i, (ry, d) in enumerate(((0, 380), (26, 330), (52, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shell_band_{i}", d, 64), *GOLD), z=110 + i * 56, ry=ry))
        parts.append(s3d.at(s3d.material(s3d.sphere("dragon_head", 150), *CRIMSON), y=-155, z=150))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_0", 44, 150, d2=10), *BRASS), x=-48, y=-155, z=230, ry=-18))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_1", 44, 150, d2=10), *BRASS), x=48, y=-155, z=230, ry=18))
        parts.append(s3d.at(s3d.material(s3d.cone("tail_spike", 90, 180, d2=10), *TEAL), y=190, z=140, rx=-90))
    return s3d.assembly("wf_ddlm_alebrije_armadillo_dragon", *parts)
