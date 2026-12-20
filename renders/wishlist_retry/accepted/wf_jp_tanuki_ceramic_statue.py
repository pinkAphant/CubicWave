"""Glazed Shigaraki ceramic tanuki raccoon-dog statue seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#8C5A38")
STRAW = ("ceramic", "#C9A86A")
DARK = ("ceramic", "#3B2314")
WHITE = ("ceramic", "#EAE4D8")


def build():
    parts = []
    with s3d.facets(8):
        # Plump pot-bellied ceramic body seated at z=0
        parts.append(s3d.at(s3d.material(s3d.sphere("tanuki_belly", 340), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("tanuki_head", 220), *CERAMIC), y=-30, z=260))
        parts.append(s3d.at(s3d.material(s3d.sphere("tanuki_muzzle", 90), *WHITE), y=-130, z=310))
        parts.append(s3d.at(s3d.material(s3d.sphere("tanuki_nose", 34), *DARK), y=-170, z=350))
        parts.append(s3d.at(s3d.material(s3d.cone("tanuki_ear_l", 64, 76), *CERAMIC), x=-68, y=-10, z=440))
        parts.append(s3d.at(s3d.material(s3d.cone("tanuki_ear_r", 64, 76), *CERAMIC), x=68, y=-10, z=440))
        # Wide straw hat
        parts.append(s3d.at(s3d.material(s3d.cylinder("straw_hat_brim", 440, 24), *STRAW), z=470))
        parts.append(s3d.at(s3d.material(s3d.cone("straw_hat_crown", 260, 110), *STRAW), z=494))
        # Front paws holding sake jug
        parts.append(s3d.at(s3d.material(s3d.sphere("tanuki_paw_l", 76), *CERAMIC), x=-72, y=-110, z=140))
        parts.append(s3d.at(s3d.material(s3d.sphere("tanuki_paw_r", 76), *CERAMIC), x=72, y=-110, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sake_jug", 110, 140), *DARK), y=-150, z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sake_cup", 56, 48), *WHITE), x=110, y=-140, z=110))
        # Curled tail behind
        parts.append(s3d.at(s3d.material(s3d.sphere("tanuki_tail", 130), *CERAMIC), y=160, z=60))

    return s3d.assembly("wf_jp_tanuki_ceramic_statue", *parts)
