"""Retro ruby-red motor scooter with rubber tires, steel rims, legshield fairing, leather saddle, and chrome headlamp."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9E1B30")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D8DEE4")
LEATHER = ("leather", "#6B3A24")
LIGHT = ("light", "#FFF0C2")


def build():
    parts = []
    with s3d.facets(8):
        # Front and rear rubber tires (d=420, width=100) centered at x=0, seated at z=0..420
        for tag, wy in [("front", -520), ("rear", 480)]:
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{tag}", 420, 100), *RUBBER),
                    x=-50,
                    y=wy,
                    z=0,
                    ry=90,
                )
            )
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"rim_{tag}", 220, 116), *CHROME),
                    x=-58,
                    y=wy,
                    z=0,
                    ry=90,
                )
            )

        # Front fork column connecting front hub (z=210) up to handlebars (z=960)
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("front_fork_stem", 48, 760), *CHROME),
                x=0,
                y=-490,
                z=210,
                rx=12,
            )
        )

    # Front fender arch over front wheel at z=410..480
    parts.append(
        s3d.at(
            s3d.material(s3d.box("front_fender", 160, 260, 70), *CRIMSON),
            x=0,
            y=-520,
            z=410,
        )
    )

    # Central footboard & chassis spine at z=240..300
    parts.append(
        s3d.at(
            s3d.material(s3d.box("scooter_footboard", 340, 720, 60), *CRIMSON),
            x=0,
            y=-60,
            z=240,
        )
    )

    # Rear engine cowling & body shell over rear wheel (overlaps tire_rear)
    parts.append(
        s3d.at(
            s3d.material(s3d.box("rear_body_cowl", 380, 560, 480), *CRIMSON),
            x=0,
            y=420,
            z=120,
        )
    )

    # Front legshield fairing rising from footboard to handlebars at z=300..900
    parts.append(
        s3d.at(
            s3d.material(s3d.box("front_legshield", 360, 90, 600), *CRIMSON),
            x=0,
            y=-410,
            z=300,
            rx=10,
        )
    )

    # Leather saddle seated on rear cowl
    parts.append(
        s3d.at(
            s3d.material(s3d.box("leather_saddle", 240, 380, 90), *LEATHER),
            x=0,
            y=320,
            z=600,
        )
    )

    # Handlebars, rubber grips, and chrome headlamp at z=860..1000
    parts.append(
        s3d.at(
            s3d.material(s3d.box("handlebar_bridge", 140, 120, 70), *CRIMSON),
            x=0,
            y=-460,
            z=860,
        )
    )
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("handlebar_tube", 34, 580), *CHROME),
                x=-290,
                y=-460,
                z=890,
                ry=90,
            )
        )
        for gx in (-300, 190):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"handle_grip_{gx}", 48, 110), *RUBBER),
                    x=gx,
                    y=-460,
                    z=890,
                    ry=90,
                )
            )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("headlamp_shell", 120, 100), *CHROME),
                x=0,
                y=-530,
                z=870,
                rx=90,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("headlamp_lens", 96, 20), *LIGHT),
                x=0,
                y=-624,
                z=882,
                rx=90,
            )
        )

    return s3d.assembly("pom_crimson_vespa_scooter", *parts)
