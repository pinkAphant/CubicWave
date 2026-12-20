"""Dapper El Catrin skeleton bust with top hat and bow tie."""
import sand3d as s3d

CERAMIC = ("ceramic", "#EFE7D8")
HAT = ("fabric", "#1E2024")
MARIGOLD = ("fabric", "#F29B1E")
BOWTIE = ("fabric", "#8E1F2B")
MUSTACHE = ("fabric", "#222222")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bust_plinth", 280, 40), *HAT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bust_neck", 76, 60), *CERAMIC), z=40))
        parts.append(s3d.at(s3d.material(s3d.sphere("calavera_head", 200), *CERAMIC), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 280, 16), *HAT), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_crown", 180, 224), *HAT), z=296))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_band", 186, 34), *MARIGOLD), z=306))
    parts.append(s3d.at(s3d.material(s3d.box("bow_tie", 96, 24, 44), *BOWTIE), y=-96, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("mustache", 76, 18, 16), *MUSTACHE), y=-98, z=160))
    return s3d.assembly("wf_ddlm_catrin_tophat_bust", *parts)
