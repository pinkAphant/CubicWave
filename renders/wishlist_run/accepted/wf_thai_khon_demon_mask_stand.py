"""Gilded Thai Khon Ramakien festival mask on stand seated at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#24A148")
BRASS = ("brass", "#E2B644")
CRIMSON = ("painted_metal", "#B81D24")
GOLD = ("brass", "#F2C94C")
DARK = ("painted_metal", "#1E2025")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mask_stand_base", 220, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mask_stand_post", 36, 240), *BRASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("khon_face", 240), *EMERALD), y=-20, z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("eye_l", 44, 24), *GOLD), x=-52, y=-128, z=340, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("eye_r", 44, 24), *GOLD), x=52, y=-128, z=340, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("grin", 110, 24, 28), *CRIMSON), y=-132, z=280))
        parts.append(s3d.at(s3d.material(s3d.cone("crown_spire", 180, 140, d2=24), *BRASS), z=440))
    return s3d.assembly("wf_thai_khon_demon_mask_stand", *parts)
