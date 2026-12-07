"""Ceramic cat-ear novelty mug with pink nose and curved tail handle (120x95x115 mm)."""
import sand3d as s3d

MUG = ("ceramic", "#F6F3EC")
PINK = ("ceramic", "#F28AB2")
EYE = ("ceramic", "#22252A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("cat_mug_body", 88, 92), *MUG))
        parts.append(s3d.at(s3d.material(s3d.cone("ear_l", 26, 26, 0), *MUG), x=-28, y=-18, z=90))
        parts.append(s3d.at(s3d.material(s3d.cone("ear_r", 26, 26, 0), *MUG), x=28, y=-18, z=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("cat_nose", 12), *PINK), y=-44, z=54))
        parts.append(s3d.at(s3d.material(s3d.sphere("cat_eye_l", 10), *EYE), x=-16, y=-42, z=66))
        parts.append(s3d.at(s3d.material(s3d.sphere("cat_eye_r", 10), *EYE), x=16, y=-42, z=66))
        parts.append(s3d.at(s3d.material(s3d.torus("tail_handle", 54, 12), *MUG), x=48, z=30, rx=90))
    return s3d.assembly("nightstand_novelty_mug_cat", *parts)
