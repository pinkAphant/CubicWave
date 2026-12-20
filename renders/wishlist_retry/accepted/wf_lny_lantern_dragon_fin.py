"""Dragon-fin ceremonial lantern with brass fins and crimson tassel."""
import sand3d as s3d

FABRIC = ("fabric", "#C91D1D")
BRASS = ("brass", "#D6A84A")
CRIMSON = ("fabric", "#8F1418")
WOOD = ("walnut", "#4E301B")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("lantern_foot", 140, 24), *WOOD))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 340, 360), *FABRIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 160, 24), *BRASS), z=384))
        parts.append(s3d.at(s3d.material(s3d.cone("top_crown", 110, 120, d2=24), *BRASS), z=408))
        parts.append(s3d.at(s3d.material(s3d.sphere("tassel_bead", 44), *CRIMSON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("dorsal_fin", 24, 120, 220), *BRASS), y=170, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("cloud_scroll_l", 120, 24, 48), *BRASS), x=-170, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("cloud_scroll_r", 120, 24, 48), *BRASS), x=170, z=240))
    return s3d.assembly("wf_lny_lantern_dragon_fin", *parts)
