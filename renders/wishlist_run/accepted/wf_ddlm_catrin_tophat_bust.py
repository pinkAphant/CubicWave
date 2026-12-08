"""Dapper El Catrin skeleton bust with top hat and bow tie (280x280x520 mm)."""
import sand3d as s3d

BONE = ("ceramic", "#EFE7D8")
HAT = ("fabric", "#1E2024")
MARIGOLD = ("light", "#F5A623")
TIE = ("fabric", "#8C1D2B")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("bust_plinth", 280, 40), *HAT))
        parts.append(s3d.at(s3d.material(s3d.sphere("calavera_head", 180), *BONE), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 280, 16), *HAT), z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_crown", 180, 164), *HAT), z=356))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_band", 186, 28), *MARIGOLD), z=360))
    parts.append(s3d.at(s3d.material(s3d.box("bow_tie", 76, 24, 44), *TIE), y=-84, z=190))
    return s3d.assembly("wf_ddlm_catrin_tophat_bust", *parts)
