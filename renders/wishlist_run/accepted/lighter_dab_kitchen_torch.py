"""Standing butane chef/dab torch seated at z=0 on wide plastic base."""
import sand3d as s3d

PLASTIC = ("plastic", "#24282C")
ALUM = ("aluminium", "#B4BCC4")
BRASS = ("brass", "#C49C42")
FLAME = ("light", "#48C8FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("torch_base", 96, 24), *PLASTIC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canister_body", 68, 104), *ALUM), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("burner_head", 48, 40, d2=24), *BRASS), z=128))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flame_tip", 10, 16), *FLAME), z=168))
    return s3d.assembly("lighter_dab_kitchen_torch", *parts)
