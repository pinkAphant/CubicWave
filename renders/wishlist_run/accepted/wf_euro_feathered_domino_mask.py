"""Feathered masquerade eye mask on brass stand with emerald and gold plumes."""
import sand3d as s3d

VELVET = ("velvet", "#1B1D22")
BRASS = ("brass", "#D6A84C")
EMERALD = ("fabric", "#229C8B")
GOLD = ("fabric", "#E0B84C")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("brass_stand_base", 120, 18), z=0)
        stem = s3d.at(s3d.cylinder("brass_stand_stem", 24, 110), z=18)
        parts.extend([s3d.material(base, *BRASS), s3d.material(stem, *BRASS)])

    # Contoured velvet domino mask (320 x 36 x 110) at z=128..238, y=-18..+18
    mask_outer = s3d.at(s3d.box("domino_mask_body", 320, 36, 110), z=128)
    eye_l = s3d.at(s3d.box("eye_cut_l", 76, 60, 44), x=-82, z=172)
    eye_r = s3d.at(s3d.box("eye_cut_r", 76, 60, 44), x=82, z=172)
    mask = s3d.cut(mask_outer, eye_l, eye_r)
    parts.append(s3d.material(mask, *VELVET))

    # Fanned emerald and gold feather plumes rising to z=280
    for i, (fx, fh, mat) in enumerate([
        (-96, 110, EMERALD),
        (-48, 138, GOLD),
        (0, 152, EMERALD),
        (48, 138, GOLD),
        (96, 110, EMERALD),
    ]):
        feather = s3d.at(
            s3d.box(f"plume_{i}", 28, 14, fh),
            x=fx,
            y=0,
            z=238 - (i % 2) * 6,
        )
        parts.append(s3d.material(feather, *mat))

    return s3d.assembly("wf_euro_feathered_domino_mask", *parts)
