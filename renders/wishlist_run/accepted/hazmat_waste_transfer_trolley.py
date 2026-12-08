"""Flatbed rad-waste transfer trolley with lead bricks seated at z=0."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D4A624")
RUBBER = ("rubber", "#222426")
LEAD = ("steel", "#5A6066")


def build():
    parts = []
    with s3d.facets(12):
        for wx in (-520, 520):
            for wy in (-280, 280):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 180, 60), *RUBBER), x=wx, y=wy, z=90, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("cart_deck", 1300, 720, 60), *YELLOW), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_l", 40, 40, 740), *YELLOW), x=-610, y=320, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_r", 40, 40, 740), *YELLOW), x=-610, y=-320, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 40, 680, 40), *YELLOW), x=-610, z=940))
    for bx in (-320, 0, 320):
        for by in (-160, 160):
            parts.append(s3d.at(s3d.material(s3d.box(f"lead_brick_{bx}_{by}", 280, 280, 180), *LEAD), x=bx, y=by, z=240))
    return s3d.assembly("hazmat_waste_transfer_trolley", *parts)
