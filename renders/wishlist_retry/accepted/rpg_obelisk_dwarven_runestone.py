"""Dwarven Runestone Marker with brass corner straps and anvil rune."""
import sand3d as s3d

ROCK_MAT = ('rock', '#5A5E64')
BRASS_MAT = ('brass', '#C89844')
RUNE_MAT = ('light', '#FFAA22')

def build():
    parts = []
    # Heavy chamfered rock stele (1000 x 820 x 1900)
    plinth = s3d.at(s3d.material(s3d.box("stele_plinth", 1000, 820, 200), *ROCK_MAT), z=0)
    stele = s3d.at(s3d.material(s3d.box("stele", 740, 560, 1700), *ROCK_MAT), z=200)
    cap = s3d.at(s3d.material(s3d.wedge("stele_cap", 740, 560, 200, top=120), *ROCK_MAT), z=1900)
    parts.extend([plinth, stele, cap])

    # Bolted brass corner straps on front (-Y) and back (+Y)
    for sx in (-320, 320):
        for sy in (-285, 285):
            strap = s3d.at(s3d.material(s3d.box(f"strap_{sx}_{sy}", 60, 24, 1820), *BRASS_MAT), x=sx, y=sy, z=40)
            parts.append(strap)

    # Glowing anvil-rune emblem on front (-Y)
    anvil_base = s3d.at(s3d.material(s3d.box("rune_anvil_foot", 240, 24, 60), *RUNE_MAT), y=-288, z=820)
    anvil_waist = s3d.at(s3d.material(s3d.box("rune_anvil_waist", 120, 24, 120), *RUNE_MAT), y=-288, z=880)
    anvil_top = s3d.at(s3d.material(s3d.box("rune_anvil_top", 320, 24, 90), *RUNE_MAT), y=-288, z=1000)
    parts.extend([anvil_base, anvil_waist, anvil_top])

    return s3d.assembly("rpg_obelisk_dwarven_runestone", *parts)
