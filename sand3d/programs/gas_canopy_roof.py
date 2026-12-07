"""gas_canopy_roof — 6000 x 3000 x 4200 Roadside Gas Station Canopy (gas-canopy-roof.glb).

Spans two 3.0 m C12 bays (6000 x 3000 mm): twin 12-gon structural steel columns on
concrete bumper island plinths supporting a 3600 mm clear-height Streamline Deco /
Dreamcast++ canopy fascia with crimson/cobalt racing stripes and twin recessed
under-canopy fluorescent light bays.
"""
import sand3d as s3d

W, D, H = 6000, 3000, 4200
CLEAR_Z = 3500
CANOPY_H = 700

STEEL = ("painted_metal", "#f2f4f7")
SLATE = ("painted_metal", "#23282d")
CRIMSON = ("painted_metal", "#b81d24")
PLINTH = ("concrete", "#9a958a")
LIGHT = ("plastic", "#f5fbff")

PIECE_META = {
    "colliderMode": "box",
    "no_collider": ["stripe_band", "canopy_light_l", "canopy_light_r"],
    "roles": {
        "canopy_deck": "roof",
        "column_l": "pillar",
        "column_r": "pillar",
        "plinth_l": "foundation",
        "plinth_r": "foundation",
        "stripe_band": "trim",
        "canopy_light_l": "light",
        "canopy_light_r": "light",
    },
}


def build():
    plinth_l = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("plinth_l", 700, 700, 600), x=-1800), 20),
        *PLINTH)
    plinth_r = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("plinth_r", 700, 700, 600), x=1800), 20),
        *PLINTH)

    col_l = s3d.material(
        s3d.at(s3d.extrude("column_l", s3d.polygon(12, 420), CLEAR_Z - 600),
               x=-1800, z=600),
        *SLATE)
    col_r = s3d.material(
        s3d.at(s3d.extrude("column_r", s3d.polygon(12, 420), CLEAR_Z - 600),
               x=1800, z=600),
        *SLATE)

    deck = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("canopy_deck", W - 40, D - 40, CANOPY_H), z=CLEAR_Z), 24),
        *STEEL)
    stripe = s3d.material(
        s3d.at(s3d.box("stripe_band", W, D, 180), z=CLEAR_Z + 260),
        *CRIMSON)

    light_l = s3d.material(
        s3d.at(s3d.box("canopy_light_l", 1800, 900, 24), x=-1500, z=CLEAR_Z - 18),
        *LIGHT, emission=1.8)
    light_r = s3d.material(
        s3d.at(s3d.box("canopy_light_r", 1800, 900, 24), x=1500, z=CLEAR_Z - 18),
        *LIGHT, emission=1.8)

    return s3d.assembly("gas_canopy_roof", deck, col_l, col_r, plinth_l, plinth_r,
                        stripe, light_l, light_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gas-canopy-roof.glb")
