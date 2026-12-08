"""Wilderness Teleport Obelisk 1100x1100x2600 mm seated at z=0: cracked basalt plinth, charred tapered spire with iron bands and rune-eye apex."""
import sand3d as s3d

ROCK = ("rock", "#323438")
IRON = ("steel", "#464A50")
RUNE = ("light", "#B858FF")


def build():
    parts = []
    with s3d.facets(6):
        plinth = s3d.at(s3d.material(s3d.box("obelisk_plinth", 1100, 1100, 220), *ROCK), z=0)
        parts.append(plinth)
        # charred tapered spire: 12-gon loft from 620 mm to 260 mm over 2100 mm
        spire = s3d.loft(
            "charred_spire",
            s3d.at(s3d.polygon(12, 620), z=220),
            s3d.at(s3d.polygon(12, 260), z=2320),
        )
        parts.append(s3d.material(spire, *ROCK))
        # iron bands around the spire
        for i, (bz, d) in enumerate(((700, 560), (1300, 460), (1900, 360))):
            band = s3d.at(s3d.material(s3d.cylinder(f"iron_band_{i}", d, 60), *IRON), z=bz)
            parts.append(band)
        # rune-eye apex
        apex = s3d.at(s3d.material(s3d.cone("rune_eye_apex", 300, 280, d2=40), *RUNE), z=2320)
        parts.append(apex)
    return s3d.assembly("rpg_obelisk_wilderness_portal", *parts)
