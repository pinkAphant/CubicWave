"""Walnut and brass botanical herbarium screw-press clamping a crimson-bound specimen folio between turned guide posts."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3520")
BRASS = ("brass", "#D6A84C")
CRIMSON = ("leather", "#921C2E")
PAPER = ("birch", "#E8DEC8")


def build():
    parts = []
    # Base walnut platen with brass corner feet at z=0..64
    parts.append(
        s3d.at(
            s3d.material(s3d.box("press_base_platen", 420, 320, 44), *WALNUT),
            z=20,
        )
    )
    with s3d.facets(8):
        for fx in (-180, 180):
            for fy in (-130, 130):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"press_foot_{fx}_{fy}", 36, 20), *BRASS),
                        x=fx,
                        y=fy,
                        z=0,
                    )
                )

    # Crimson leather-bound botanical specimen folio + cream pages at z=64..144
    parts.append(
        s3d.at(
            s3d.material(s3d.box("folio_cover_bottom", 300, 240, 14), *CRIMSON),
            z=64,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("folio_pages_block", 284, 224, 52), *PAPER),
            z=78,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("folio_cover_top", 300, 240, 14), *CRIMSON),
            z=130,
        )
    )

    # Upper walnut clamping platen at z=144..184
    parts.append(
        s3d.at(
            s3d.material(s3d.box("press_upper_platen", 420, 320, 40), *WALNUT),
            z=144,
        )
    )

    # Twin brass guide posts + top bridge yoke at z=64..284
    with s3d.facets(8):
        for px in (-180, 180):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"guide_post_{px}", 26, 220), *BRASS),
                    x=px,
                    y=0,
                    z=64,
                )
            )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("press_bridge_yoke", 436, 60, 36), *WALNUT),
            z=264,
        )
    )

    # Central brass acme screw & T-handle wheel at z=184..360
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("press_screw_shaft", 32, 160), *BRASS),
                z=184,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("press_handwheel_hub", 56, 26), *BRASS),
                z=344,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("press_t_bar", 22, 240), *BRASS),
                z=346,
                ry=90,
            )
        )

    return s3d.assembly("pom_botanical_herbarium_press", *parts)
