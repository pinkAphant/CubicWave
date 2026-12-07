"""Crimson enamel and brass lever espresso machine with carved drip tray cavity, dual portafilter, and articulated pull lever."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9B1B30")
BRASS = ("brass", "#D6A84C")
CHROME = ("chrome", "#D8DEE4")
WALNUT = ("walnut", "#5B3622")
STEEL = ("steel", "#454A50")

WIDTH = 340
DEPTH = 420
HEIGHT = 460


def build():
    parts = []
    # Four rubber-trimmed brass feet at z=0..24
    with s3d.facets(8):
        for fx in (-130, 130):
            for fy in (-160, 160):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"espresso_foot_{fx}_{fy}", 36, 24), *BRASS),
                        x=fx,
                        y=fy,
                        z=0,
                    )
                )

    # Lower drip-tray base with carved cavity at z=24..94
    drip_outer = s3d.at(
        s3d.material(s3d.box("drip_base", WIDTH, DEPTH, 70), *STEEL),
        y=0,
        z=24,
    )
    drip_cut = s3d.at(
        s3d.box("drip_cavity_cut", WIDTH - 40, 160, 44),
        y=-110,
        z=56,
    )
    drip_base = s3d.cut(drip_outer, drip_cut)
    parts.append(drip_base)

    # Slotted chrome drip grate resting across drip tray rim at z=94..104
    for i in range(5):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"drip_slat_{i}", WIDTH - 20, 12, 10), *CHROME),
                y=-180 + i * 26,
                z=94,
            )
        )

    # Rear crimson boiler tower (300 x 240 x 330) at z=94..424, y=60 (spans -60..180)
    tower = s3d.at(
        s3d.material(s3d.box("boiler_tower", 300, 240, 330), *CRIMSON),
        y=60,
        z=94,
    )
    parts.append(tower)

    # Brass cup-warmer gallery rail at top z=424..440
    parts.append(
        s3d.at(
            s3d.material(s3d.box("cup_warmer_plate", 276, 216, 16), *BRASS),
            y=60,
            z=424,
        )
    )
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("pressure_gauge_bezel", 64, 24), *BRASS),
                y=-54,
                z=330,
                rx=90,
            )
        )
        # Group head cylinder projecting forward from tower (y=-160..-50, overlaps tower at -60)
        group_head = s3d.at(
            s3d.material(s3d.cylinder("group_head_bell", 110, 110), *BRASS),
            y=-105,
            z=250,
        )
        parts.append(group_head)
        # Portafilter basket + walnut handle
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("portafilter_basket", 84, 42), *CHROME),
                y=-105,
                z=208,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("portafilter_handle", 30, 140), *WALNUT),
                y=-140,
                z=215,
                rx=90,
            )
        )

        # Articulated lever arm + walnut knob pivoted on group head
        lever_arm = s3d.at(
            s3d.material(s3d.box("lever_arm_bar", 22, 22, 220), *CHROME),
            x=0,
            y=-105,
            z=360,
        )
        lever_knob = s3d.at(
            s3d.material(s3d.cylinder("lever_walnut_knob", 40, 80), *WALNUT),
            x=0,
            y=-105,
            z=570,
        )
        lever_grp = s3d.group("espresso_lever_grp", lever_arm, lever_knob)
        parts.append(
            s3d.joint(
                "brew_lever_pull",
                lever_grp,
                on=s3d.bbox(group_head, "+Z"),
                kind="revolute",
                axis="X",
                range=(0, 65),
            )
        )

    return s3d.assembly("pom_crimson_espresso_lever", *parts)
