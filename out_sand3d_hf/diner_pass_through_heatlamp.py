"""Kitchen-to-server pass-through stainless double overshelf with heat lamps and ticket rail."""
import sand3d as s3d

CHROME = ("chrome", "#D2D8E0")
BRUSHED = ("brushed_steel", "#C6CCD2")
ALUM = ("aluminium", "#BCC4CC")
PAPER = ("ceramic", "#F7F4EC")
COPPER = ("copper", "#C47442")
HEAT_LIGHT = ("light", "#FF6B35")

W, D, H = 1800, 420, 740


def build():
    parts = []
    # Four chrome tubular posts at z=0 .. 740
    with s3d.facets(8):
        for idx, (px, py) in enumerate(((-860, -175), (860, -175), (-860, 175), (860, 175))):
            foot = s3d.at(s3d.material(s3d.cylinder(f"post_flange_{idx+1}", 54, 16), *CHROME), x=px, y=py, z=0)
            post = s3d.at(s3d.material(s3d.cylinder(f"support_post_{idx+1}", 32, 728), *CHROME), x=px, y=py, z=12)
            parts.extend([foot, post])

    # Two brushed_steel plate-warming shelves at z=360 and z=680 (1800 x 420 x 32)
    shelf_low = s3d.at(s3d.material(s3d.box("lower_warming_shelf", 1800, 420, 32), *BRUSHED), x=0, y=0, z=360)
    shelf_top = s3d.at(s3d.material(s3d.box("upper_warming_shelf", 1800, 420, 32), *BRUSHED), x=0, y=0, z=680)
    parts.extend([shelf_low, shelf_top])

    # Aluminium ticket-grab rail across front edge of upper shelf + white paper order-ticket tabs
    ticket_rail = s3d.at(s3d.material(s3d.box("ticket_grab_rail", 1720, 18, 28), *ALUM), x=0, y=-202, z=682)
    parts.append(ticket_rail)
    for t_i, tx in enumerate((-620, -340, -60, 260, 580)):
        ticket = s3d.at(s3d.material(s3d.box(f"order_ticket_{t_i+1}", 78, 10, 110), *PAPER), x=tx, y=-204, z=576)
        parts.append(ticket)

    # Two underside copper heat-lamp shades emitting warm red-orange light under lower shelf
    with s3d.facets(10):
        for side, lx in (("left", -480), ("right", 480)):
            stem = s3d.at(s3d.material(s3d.cylinder(f"lamp_stem_{side}", 24, 48), *CHROME), x=lx, y=0, z=316)
            shade = s3d.at(
                s3d.material(s3d.cone(f"copper_lamp_shade_{side}", 190, 96, d2=64), *COPPER),
                x=lx, y=0, z=224,
            )
            bulb = s3d.at(
                s3d.material(s3d.cylinder(f"heat_lamp_glow_{side}", 136, 16), *HEAT_LIGHT),
                x=lx, y=0, z=216,
            )
            parts.extend([stem, shade, bulb])

    return s3d.assembly("diner_pass_through_heatlamp", *parts)
