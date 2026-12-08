"""sd_vampire_coffin_mossy_grave_popout — 880x2100x520 mm graveyard dirt-mound coffin seated at z=0.

Irregular `soil` (#4E3D2E) earthen mound base (`s3d.facets(8)`) with `moss` (#446134) patches and a
15-degree tilted `oak` (#5A3B24) rough-plank coffin emerging from the mound.
"""
import sand3d as s3d

SOIL = ("soil", "#4E3D2E")
MOSS = ("moss", "#446134")
OAK = ("oak", "#5A3B24")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "coffin_body",
    "mass_kg": {"coffin_body": 42.0},
    "root_extras": {"propRole": "vampire_coffin", "socketType": "prop", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        mound = s3d.at(s3d.box("soil_mound", 880, 2100, 220), z=0)
        parts.append(s3d.material(mound, *SOIL))
        for i, (mx, my) in enumerate(((-260, -620), (250, 480), (-200, 620), (280, -300))):
            patch = s3d.at(s3d.box(f"moss_patch_{i}", 220, 260, 24), x=mx, y=my, z=208)
            parts.append(s3d.material(patch, *MOSS))

    # rough-plank coffin emerging at 15 degrees
    coffin = s3d.at(s3d.box("coffin_body", 520, 1900, 300), z=0)
    lid = s3d.at(s3d.box("coffin_lid", 560, 1960, 60), z=300)
    plank_a = s3d.at(s3d.box("coffin_plank_a", 540, 120, 40), y=-600, z=340)
    plank_b = s3d.at(s3d.box("coffin_plank_b", 540, 120, 40), y=600, z=340)
    coffin = s3d.join(coffin, lid, plank_a, plank_b)
    coffin = s3d.material(coffin, *OAK)
    coffin = s3d.at(coffin, z=220, ry=15)
    parts.append(coffin)
    return s3d.assembly("sd_vampire_coffin_mossy_grave_popout", *parts)
