"""Stylized low-poly steel-framed marathon distance totem on concrete base."""
import sand3d as s3d

STEEL = ("painted_metal", "#265898")
CONCRETE = ("concrete", "#888A88")
WHITE = ("painted_metal", "#F4F6F8")
ORANGE = ("painted_metal", "#E86A28")


def build():
    parts = []
    # Concrete base seated at z=0
    base = s3d.at(s3d.material(s3d.box("marathon_base", 620, 620, 160), *CONCRETE), z=0)
    parts.append(base)

    # Twin steel-framed distance totem posts
    with s3d.facets(8):
        for side, px in [("left", -220), ("right", 220)]:
            post = s3d.at(
                s3d.material(s3d.cylinder(f"marathon_post_{side}", 56, 2040), *STEEL),
                x=px,
                z=160,
            )
            parts.append(post)

    # Bold mile numeral panel (860 mm wide)
    panel = s3d.at(
        s3d.material(s3d.box("marathon_mile_panel", 860, 48, 420), *STEEL),
        z=1480,
    )
    parts.append(panel)

    # White numeral relief bars & orange accent stripe
    for i, bx in enumerate([-240, -80, 80, 240]):
        bar = s3d.at(
            s3d.material(s3d.box(f"mile_numeral_bar_{i}", 64, 20, 220), *WHITE),
            x=bx,
            y=-30,
            z=1580,
        )
        parts.append(bar)

    accent = s3d.at(
        s3d.material(s3d.box("mile_accent_stripe", 860, 56, 64), *ORANGE),
        z=1380,
    )
    parts.append(accent)

    return s3d.assembly("ev_ceremony_props_marathon_mile_marker", *parts)
