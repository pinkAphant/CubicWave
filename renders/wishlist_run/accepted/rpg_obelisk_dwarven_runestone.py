"""Dwarven Runestone Marker 1000x820x2100 mm seated at z=0: heavy chamfered
`rock` (#5a5e64) stele framed by bolted `brass` (#c89844) corner straps and
`light` (#ffaa22) anvil-rune emblem (`s3d.facets(8)`)."""
import sand3d as s3d

ROCK = ("rock", "#5A5E64")
BRASS = ("brass", "#C89844")
RUNE = ("light", "#FFAA22")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cone("plinth", 1000, 220, 880), *ROCK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stele", 700, 1620), *ROCK), z=220))
        parts.append(s3d.at(s3d.material(s3d.dome("stele_cap", 700, 260), *ROCK), z=1840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("strap_bl", 90, 1500), *BRASS), x=-250, y=-250, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("strap_br", 90, 1500), *BRASS), x=250, y=-250, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("strap_fl", 90, 1500), *BRASS), x=-250, y=250, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("strap_fr", 90, 1500), *BRASS), x=250, y=250, z=220))
        parts.append(s3d.at(s3d.material(s3d.box("rune_bar", 300, 60, 90), *RUNE), y=-330, z=1150))
        parts.append(s3d.at(s3d.material(s3d.box("rune_stem", 90, 60, 420), *RUNE), y=-330, z=760))
        parts.append(s3d.at(s3d.material(s3d.box("rune_foot", 220, 60, 80), *RUNE), y=-330, z=680))
    return s3d.assembly("rpg_obelisk_dwarven_runestone", *parts)
