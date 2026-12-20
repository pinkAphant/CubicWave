"""Coiled feathered-serpent alebrije with fanned crest collar and rattle tail."""
import math
import sand3d as s3d

EMERALD = ("painted_metal", "#24A148")
GOLD = ("painted_metal", "#F2B705")
CRIMSON = ("painted_metal", "#D92632")
OBSIDIAN = ("painted_metal", "#1E2025")
TEAL = ("painted_metal", "#18A89B")


def build():
    parts = []
    with s3d.facets(12):
        # Coiled emerald serpent body at z=0..220
        parts.append(s3d.at(s3d.material(s3d.cylinder("serpent_coil_1", 420, 110), *EMERALD), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("serpent_coil_2", 320, 100), *EMERALD), z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("serpent_neck", 140, 220), *EMERALD), z=210))

        # Fanned crest collar (12-gon disc standing upright)
        parts.append(s3d.at(s3d.material(s3d.cylinder("crest_collar", 320, 24), *GOLD), y=12, z=460, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crest_inlay", 200, 32), *CRIMSON), y=16, z=460, rx=90))

        # Serpent head + snout + eyes
        parts.append(s3d.at(s3d.material(s3d.sphere("serpent_head", 150), *EMERALD), z=430))
        parts.append(s3d.at(s3d.material(s3d.box("serpent_snout", 90, 90, 60), *GOLD), y=-85, z=470))
        parts.append(s3d.at(s3d.material(s3d.box("eye_left", 24, 24, 24), *OBSIDIAN), x=-42, y=-62, z=520))
        parts.append(s3d.at(s3d.material(s3d.box("eye_right", 24, 24, 24), *OBSIDIAN), x=42, y=-62, z=520))

        # Rattle tail curling up on +Y side
        parts.append(s3d.at(s3d.material(s3d.cylinder("rattle_stem", 44, 180), *TEAL), y=170, z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("rattle_bell", 90), *GOLD), y=170, z=280))

    return s3d.assembly("wf_ddlm_alebrije_feathered_serpent", *parts)
