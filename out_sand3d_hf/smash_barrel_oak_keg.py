"""smash_barrel_oak_keg: bulged smashable oak stave barrel keg at z=0 (620x620x880mm).

Faceted (12) revolved oak stave body bulging from d=510 at the base to d=620 at mid-bulge (z=440) and back to d=510 at z=880, with a recessed sealed top head croze (26mm deep) and four rusted dark steel hoop bands seated tight at z=60, 260, 620, and 820.
"""
import sand3d as s3d

OAK = ("oak", "#8A5A2E")
HOOP = ("steel", "#4A3428")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_barrel_oak_keg",
    "mass_kg": {"smash_barrel_oak_keg": 28.0},
    "root_extras": {"propRole": "smashable_barrel", "socketType": "prop", "contactDots": []},
}

# (z_base, band_height, band_outer_d) hugging the stave profile
HOOPS = (
    ("hoop_low", 60, 26, 548),
    ("hoop_midlow", 260, 26, 602),
    ("hoop_midhigh", 620, 26, 602),
    ("hoop_top", 820, 26, 548),
)


def build():
    profile = s3d.poly([
        (0, 0), (255, 0), (285, 150), (310, 440), (285, 730), (255, 880), (0, 880),
    ])
    with s3d.facets(12):
        staves = s3d.revolve("oak_staves", profile)
        croze = s3d.cylinder("croze_cutter", 440, 30)
        s3d.at(croze, z=854)
        staves = s3d.cut(staves, croze)
        staves = s3d.material(staves, *OAK)
        s3d.at(staves, z=0)

        parts = [staves]
        for name, z0, h, d in HOOPS:
            band = s3d.material(s3d.cylinder(name, d, h), *HOOP)
            s3d.at(band, z=z0)
            parts.append(band)

    return s3d.assembly("smash_barrel_oak_keg", *parts)
