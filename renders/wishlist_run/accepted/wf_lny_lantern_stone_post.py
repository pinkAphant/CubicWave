"""Carved granite courtyard lantern post with pierced firebox and pagoda cap."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8C8A")
LIGHT = ("light", "#FFAA33")


def build():
    parts = []
    # Stepped concrete plinth seated at z=0
    step_1 = s3d.at(s3d.material(s3d.box("plinth_step_1", 420, 420, 120), *CONCRETE), z=0)
    step_2 = s3d.at(s3d.material(s3d.box("plinth_step_2", 320, 320, 100), *CONCRETE), z=120)
    parts.extend([step_1, step_2])

    with s3d.facets(8):
        shaft = s3d.at(s3d.material(s3d.cylinder("octagonal_shaft", 180, 620), *CONCRETE), z=220)
        firebox = s3d.at(s3d.material(s3d.cylinder("firebox_chamber", 260, 260), *CONCRETE), z=840)
        core = s3d.at(s3d.material(s3d.cylinder("warm_light_core", 180, 200), *LIGHT), z=870)
        cap = s3d.at(s3d.material(s3d.cone("pagoda_cap", 420, 220, d2=60), *CONCRETE), z=1100)
        finial = s3d.at(s3d.material(s3d.sphere("cap_finial", 130), *CONCRETE), z=1320)
        parts.extend([shaft, firebox, core, cap, finial])

    return s3d.assembly("wf_lny_lantern_stone_post", *parts)
