"""ss_plant_hydro: 400 x 400 x 800 hydroponic planter, 14 kg dynamic prop.

hydro_base (slate, 400 x 400 x 300, z 0..300) carries the mass; hydro_tray
(walnut #6b4a2e, 360 x 360 x 40, z 300..340) sits inset on the planter rim;
hydro_plant (plastic teal-green #3fae6a, two 200 x 20 x 200 leaf slabs joined,
z 340..540) stands on the tray; hydro_posts (steel, two 20 x 20 x 420 joined at
x=+-160, z 340..760) carry hydro_light (light #bffaf2, 360 x 30 x 40,
z 760..800, no_collider) at the full 800 height. No cuts, no s3d.cylinder.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")
WALNUT = ("walnut", "#6b4a2e")
PLANT = ("plastic", "#3fae6a")
GROW = ("light", "#bffaf2")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "hydro_base",
    "mass_kg": {"hydro_base": 14.0},
    "root_extras": {
        "propRole": "hydro_planter",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["hydro_light"],
}


def build():
    base = s3d.material(
        s3d.at(s3d.box("hydro_base", 400, 400, 300), z=0), *SLATE
    )
    tray = s3d.material(
        s3d.at(s3d.box("hydro_tray", 360, 360, 40), z=300), *WALNUT
    )
    plant = s3d.material(
        s3d.at(s3d.box("hydro_plant", 200, 20, 200), y=-60, z=340), *PLANT
    )
    plant = s3d.join(plant, s3d.material(
        s3d.at(s3d.box("hydro_leaf_b", 200, 20, 200), y=60, z=340), *PLANT))
    posts = s3d.material(
        s3d.at(s3d.box("hydro_posts", 20, 20, 420), x=160, z=340), *STEEL
    )
    posts = s3d.join(posts, s3d.material(
        s3d.at(s3d.box("hydro_post_b", 20, 20, 420), x=-160, z=340), *STEEL))
    light = s3d.material(
        s3d.at(s3d.box("hydro_light", 360, 30, 40), z=760), *GROW, emission=1.0
    )

    return s3d.assembly("ss_plant_hydro", base, tray, plant, posts, light)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_plant_hydro_0.4x0.4x0.8.glb")
