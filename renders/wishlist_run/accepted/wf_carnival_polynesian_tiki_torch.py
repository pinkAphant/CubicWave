"""Carved wooden tiki torch post with woven bamboo canister and glowing flame."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
BAMBOO = ("pine", "#C89B58")
FLAME = ("light", "#FF7326")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_base", 320, 80), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_post", 180, 1220), *OAK), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_collar", 220, 60), *OAK), z=1300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_canister", 260, 240), *BAMBOO), z=1360))
        parts.append(s3d.at(s3d.material(s3d.cone("tiki_flame", 140, 150, d2=20), *FLAME), z=1600))
    return s3d.assembly("wf_carnival_polynesian_tiki_torch", *parts)
