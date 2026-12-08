"""Kraken Beak & Harpoon Trophy 880x620x1140 mm seated at z=0: driftwood oak plinth mounting a massive hooked plastic sea-beast beak pierced by a steel harpoon (s3d.facets(8))."""
import sand3d as s3d

OAK = ("oak", "#705840")
BEAK = ("plastic", "#2C2428")
STEEL = ("steel", "#9AA4AE")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_base", 420, 90), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_post", 120, 320), *OAK), z=90))
        # Massive hooked sea-beast beak: lower jaw + upper hooked beak
        parts.append(s3d.at(s3d.material(s3d.cone("lower_jaw", 260, 520, d2=60), *BEAK), x=-260, z=520, ry=78))
        parts.append(s3d.at(s3d.material(s3d.cone("upper_beak", 300, 620, d2=40), *BEAK), x=-220, z=620, ry=62))
        parts.append(s3d.at(s3d.material(s3d.sphere("beak_knuckle", 220), *BEAK), x=-280, z=560))
        # Harpoon piercing the beak diagonally
        parts.append(s3d.at(s3d.material(s3d.cylinder("harpoon_shaft", 44, 1080), *STEEL), x=-120, z=120, ry=-38))
        parts.append(s3d.at(s3d.material(s3d.cone("harpoon_tip", 90, 180, d2=0), *STEEL), x=320, z=960, ry=-38))
        parts.append(s3d.at(s3d.material(s3d.box("harpoon_barb", 140, 20, 20), *STEEL), x=280, z=900, ry=-38))
    return s3d.assembly("pirate_kraken_jaw_trophy", *parts)
