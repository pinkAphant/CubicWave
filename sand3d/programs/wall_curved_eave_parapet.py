"""wall_curved_eave_parapet — Neo-Edo plaster wall with stepped upswept slate eaves.

Envelope: 3000 x 600 x 3000 mm (X in [-1500, +1500], Y in [-500, +100], Z in [0, 3000]).
Three corbelled slate eave tiers sweep outward 400 mm toward -Y with 7 stepped kawara
ridge ribs and a warm amber under-eave lantern strip.
"""
import sand3d as s3d

PLASTER = ("concrete", "#edeae0")
TIMBER = ("walnut", "#2b221e")
SLATE = ("painted_metal", "#1f242c")
RIB_SLATE = ("painted_metal", "#161a20")
LANTERN = ("light", "#ffbe55")

PIECE_META = {"no_collider": ["ridge_ribs", "lantern_glow"]}


def build():
    frieze = s3d.material(
        s3d.at(s3d.box("frieze", 3000, 220, 260), y=-10, z=0), *TIMBER
    )
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", 3000, 200, 2660), y=0, z=260), *PLASTER
    )
    parapet_cap = s3d.material(
        s3d.at(s3d.box("parapet_cap", 3000, 220, 80), y=-10, z=2920), *SLATE
    )

    eave_step_1 = s3d.material(
        s3d.at(s3d.box("eave_step_1", 3000, 140, 140), y=-170, z=2250), *SLATE
    )
    eave_step_2 = s3d.material(
        s3d.at(s3d.box("eave_step_2", 3000, 170, 150), y=-295, z=2390), *SLATE
    )
    eave_tip = s3d.material(
        s3d.at(s3d.box("eave_tip", 3000, 150, 240), y=-425, z=2540), *SLATE
    )

    ridge_ribs = None
    for rx in (-1260, -840, -420, 0, 420, 840, 1260):
        name = "ridge_ribs" if ridge_ribs is None else "rib_1"
        r1 = s3d.material(
            s3d.at(s3d.box(name, 60, 100, 60), x=rx, y=-160, z=2390), *RIB_SLATE
        )
        r2 = s3d.material(
            s3d.at(s3d.box("rib_2", 60, 140, 70), x=rx, y=-280, z=2540), *RIB_SLATE
        )
        r3 = s3d.material(
            s3d.at(s3d.box("rib_3", 60, 140, 80), x=rx, y=-420, z=2780), *RIB_SLATE
        )
        ridge_ribs = r1 if ridge_ribs is None else s3d.join(ridge_ribs, r1)
        ridge_ribs = s3d.join(ridge_ribs, r2, r3)

    lantern_glow = s3d.material(
        s3d.at(s3d.box("lantern_glow", 2600, 30, 40), y=-150, z=2210),
        *LANTERN,
        emission=1.0,
    )

    return s3d.assembly(
        "wall_curved_eave_parapet",
        frieze,
        core_wall,
        parapet_cap,
        eave_step_1,
        eave_step_2,
        eave_tip,
        ridge_ribs,
        lantern_glow,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_curved_eave_parapet_3x3.glb")
