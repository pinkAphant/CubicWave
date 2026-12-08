"""West African 21-string kora gourd harp on stand seated at z=0: half-calabash `oak` (#8a5a36) resonator (`s3d.facets(10)`) with long hardwood neck and dual handgrips."""
import sand3d as s3d

OAK = ("oak", "#8A5A36")
BRASS = ("brass", "#D6A84C")
LEATHER = ("leather", "#5A3820")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_base", 460, 40), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 48, 420), *OAK), z=40))
        parts.append(s3d.at(s3d.material(s3d.sphere("gourd_resonator", 420), *OAK), z=420))
    parts.append(s3d.at(s3d.material(s3d.box("neck", 64, 64, 920), *OAK), z=800))
    parts.append(s3d.at(s3d.material(s3d.box("bridge", 220, 24, 32), *LEATHER), y=-190, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("handgrip_l", 36, 36, 180), *LEATHER), x=-180, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("handgrip_r", 36, 36, 180), *LEATHER), x=180, z=620))
    return s3d.assembly("wf_african_kora_lute_stand", *parts)
