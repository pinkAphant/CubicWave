"""Masquerade velvet cape & tricorn hat mannequin seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
VELVET = ("velvet", "#8A1822")
GOLD = ("brass", "#D8A84E")
MARBLE = ("marble", "#EAE4D8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_base", 360, 48), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_column", 90, 1020), *WALNUT), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_collar", 180, 36), *WALNUT), z=1068))
        parts.append(s3d.at(s3d.material(s3d.sphere("mannequin_head", 220), *MARBLE), z=1260))

    # Sweeping velvet cloak draped over shoulders down to stand_base
    parts.append(s3d.at(s3d.material(s3d.cone("velvet_cloak", 460, 1080, d2=220), *VELVET), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("cloak_collar", 260, 260, 60), *VELVET), z=1128))

    # Gold-braided tricorn hat
    parts.append(s3d.at(s3d.material(s3d.box("tricorn_brim", 340, 340, 24), *VELVET), z=1430))
    parts.append(s3d.at(s3d.material(s3d.box("tricorn_crown", 200, 200, 126), *VELVET), z=1454))
    parts.append(s3d.at(s3d.material(s3d.box("tricorn_braid", 210, 210, 18), *GOLD), z=1454))

    return s3d.assembly("wf_euro_velvet_cape_bust", *parts)
