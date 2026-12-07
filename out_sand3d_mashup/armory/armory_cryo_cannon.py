"""Stylized sci-fi cryo-freeze cannon game prop with twin frost tanks and pressure valve."""
import sand3d as s3d

WHITE_SHELL = ("glossy_plastic", "#DFE7EE")
SLATE = ("steel", "#34414E")
COBALT = ("painted_metal", "#2566A8")
FROST = ("light", "#7CEEFF")
CHROME = ("chrome", "#C6D2DC")
RUBBER = ("rubber", "#1E242B")


def build():
    parts = []

    # Rear pistol grip + lower support cradle seated squarely at z=0
    grip_base = s3d.at(
        s3d.material(s3d.box("cryo_grip_base", 36, 48, 12), *RUBBER),
        y=186,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("cryo_grip", 34, 42, 92), *RUBBER),
        y=180,
        z=10,
        rx=-12,
    )
    fore_cradle = s3d.at(
        s3d.material(s3d.box("cryo_fore_cradle", 52, 96, 18), *SLATE),
        y=-60,
        z=0,
    )
    fore_strut = s3d.at(
        s3d.material(s3d.box("cryo_fore_strut", 44, 54, 78), *SLATE),
        y=-60,
        z=16,
    )
    parts.extend([grip_base, grip, fore_cradle, fore_strut])

    # Bulky white & slate main cryo housing + rear shoulder pad
    chassis = s3d.at(
        s3d.material(s3d.box("cryo_chassis", 96, 330, 108), *WHITE_SHELL),
        y=46,
        z=88,
    )
    top_spine = s3d.at(
        s3d.material(s3d.box("cryo_top_spine", 62, 260, 26), *SLATE),
        y=34,
        z=192,
    )
    shoulder_pad = s3d.at(
        s3d.material(s3d.box("cryo_shoulder_pad", 78, 30, 118), *RUBBER),
        y=220,
        z=76,
    )
    parts.extend([chassis, top_spine, shoulder_pad])

    # Twin pressurized frosted cryo tanks mounted left & right
    with s3d.facets(10):
        for side, sx in (("l", -74), ("r", 74)):
            tank = s3d.at(
                s3d.material(s3d.cylinder(f"cryo_tank_{side}", 64, 240), *COBALT),
                x=sx,
                y=146,
                z=142,
                rx=90,
            )
            cap_front = s3d.at(
                s3d.material(s3d.cone(f"cryo_tank_cap_f_{side}", 64, 26, d2=26), *CHROME),
                x=sx,
                y=-92,
                z=142,
                rx=90,
            )
            cap_rear = s3d.at(
                s3d.material(s3d.cone(f"cryo_tank_cap_r_{side}", 64, 26, d2=26), *CHROME),
                x=sx,
                y=144,
                z=142,
                rx=-90,
            )
            glow_strip = s3d.at(
                s3d.material(s3d.box(f"cryo_frost_gauge_{side}", 10, 150, 14), *FROST),
                x=sx + (-30 if sx < 0 else 30),
                y=26,
                z=135,
            )
            parts.extend([tank, cap_front, cap_rear, glow_strip])

    # Wide frosted emitter barrel + glowing core + triple radiator collar fins
    with s3d.facets(10):
        emitter_core = s3d.at(
            s3d.material(s3d.cylinder("cryo_emitter_core", 52, 276), *FROST),
            y=-114,
            z=142,
            rx=90,
        )
        emitter_nozzle = s3d.at(
            s3d.material(s3d.cone("cryo_emitter_nozzle", 64, 64, d2=96), *SLATE),
            y=-366,
            z=142,
            rx=90,
        )
        for idx, fy in enumerate((-168, -228, -288), 1):
            fin = s3d.at(
                s3d.material(s3d.cylinder(f"cryo_radiator_fin_{idx}", 96, 18), *CHROME),
                y=fy,
                z=142,
                rx=90,
            )
            parts.append(fin)
    parts.extend([emitter_core, emitter_nozzle])

    # Top pressure valve handwheel on revolute joint
    with s3d.facets(8):
        valve_stem = s3d.at(
            s3d.material(s3d.cylinder("cryo_valve_stem", 16, 24), *CHROME),
            y=48,
            z=216,
        )
        valve_wheel = s3d.at(
            s3d.material(s3d.torus("cryo_valve_wheel", 58, 12), *COBALT),
            y=48,
            z=238,
        )
    valve_cross = s3d.at(
        s3d.material(s3d.box("cryo_valve_spoke", 56, 10, 10), *CHROME),
        y=48,
        z=233,
    )
    valve_group = s3d.group("cryo_valve_group", valve_stem, valve_wheel, valve_cross)
    parts.append(
        s3d.joint(
            "valve_spin",
            valve_group,
            on=s3d.bbox(top_spine, "+Z"),
            kind="revolute",
            axis="+Z",
            range=(0, 360),
        )
    )

    return s3d.assembly("armory_cryo_cannon", *parts)
