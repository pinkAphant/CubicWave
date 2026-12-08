"""Rolling MIG wire-feed welder cart with red welder box, argon bottle, and coiled gun whip."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5A88")
RED = ("painted_metal", "#B82E26")
RUBBER = ("rubber", "#222426")
STEEL = ("brushed_steel", "#B8C0C8")
BRASS = ("brass", "#C89B42")


def build():
    parts = []
    # 4 caster wheels (d=80, z=0..80)
    with s3d.facets(8):
        for wx in (-220, 220):
            for wy in (-340, 340):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 80, 44), *RUBBER), x=wx - 22, y=wy, z=40, ry=90))

    # Angled steel trolley frame (540 x 860 x 1080)
    parts.append(s3d.at(s3d.material(s3d.box("trolley_base", 540, 860, 40), *BLUE), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("trolley_post_l", 40, 40, 960), *BLUE), x=-250, y=380, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("trolley_post_r", 40, 40, 960), *BLUE), x=250, y=380, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("trolley_top_bar", 540, 40, 40), *BLUE), y=380, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("trolley_handle", 500, 36, 36), *RUBBER), y=380, z=960))

    # Red MIG welder box seated on trolley_base
    parts.append(s3d.at(s3d.material(s3d.box("mig_welder_box", 420, 480, 420), *RED), y=40, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("mig_front_panel", 360, 24, 280), *STEEL), y=-208, z=180))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wire_spool", 180, 60), *BRASS), x=210, y=40, z=320, ry=90))

    # Rear argon shielding bottle on chain
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("argon_bottle", 140, 620), *STEEL), x=200, y=320, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("argon_valve", 44, 60), *BRASS), x=200, y=320, z=740))

    # Coiled rubber gun whip on side hook
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("gun_whip_coil", 220, 28), *RUBBER), x=-240, y=-120, z=420, ry=90))

    return s3d.assembly("welding_mig_wire_cart", *parts)
