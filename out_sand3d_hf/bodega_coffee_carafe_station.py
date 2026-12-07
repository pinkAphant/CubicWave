"""Self-serve bodega hot-coffee counter station (1200x640x1320mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3D26")
MARBLE = ("marble", "#2A2D30")
STEEL = ("brushed_steel", "#C4CCD2")
PLASTIC = ("plastic", "#24262A")
LEVER_ORANGE = ("plastic", "#D95F2B")
LEVER_BLACK = ("plastic", "#1B1D20")
BRASS = ("brass", "#D4A446")


def build():
    # Hollowed walnut base cabinet (1200x620x860 at z=0)
    cab_raw = s3d.box("coffee_cabinet_raw", 1200, 620, 860)
    cab_cut = s3d.at(s3d.box("coffee_cabinet_cut", 1100, 520, 760), x=0, y=-60, z=50)
    cabinet = s3d.at(s3d.material(s3d.cut(cab_raw, cab_cut), *WALNUT), x=0, y=10, z=0)

    # Twin hinged front doors (-Y)
    door_l = s3d.at(s3d.material(s3d.box("cabinet_door_l_panel", 542, 22, 750), *WALNUT), x=-274, y=-298, z=55)
    knob_l = s3d.at(s3d.material(s3d.box("cabinet_door_l_knob", 18, 18, 60), *BRASS), x=-36, y=-312, z=600)
    door_l_grp = s3d.group("cabinet_door_l_group", door_l, knob_l)
    s3d.joint("cabinet_door_l", door_l_grp, on=s3d.bbox(cabinet, "-X-Y-Z"), kind="revolute", axis="Z", range=(0, 100))

    door_r = s3d.at(s3d.material(s3d.box("cabinet_door_r_panel", 542, 22, 750), *WALNUT), x=274, y=-298, z=55)
    knob_r = s3d.at(s3d.material(s3d.box("cabinet_door_r_knob", 18, 18, 60), *BRASS), x=36, y=-312, z=600)
    door_r_grp = s3d.group("cabinet_door_r_group", door_r, knob_r)
    s3d.joint("cabinet_door_r", door_r_grp, on=s3d.bbox(cabinet, "+X-Y-Z"), kind="revolute", axis="-Z", range=(0, 100))

    # Black marble top (z=860..900)
    marble_top = s3d.at(s3d.material(s3d.chamfer(s3d.box("marble_countertop", 1200, 640, 40), 4), *MARBLE), x=0, y=0, z=860)

    parts = [cabinet, door_l_grp, door_r_grp, marble_top]

    # 3 tall brushed_steel thermal pump airpots (d=170, h=380 at z=900 -> top z=1280 + 40mm lever = 1320)
    with s3d.facets(12):
        for i, (ax, lmat) in enumerate([(-400, LEVER_ORANGE), (-180, LEVER_BLACK), (40, LEVER_BLACK)]):
            pot = s3d.at(s3d.material(s3d.cylinder(f"airpot_body_{i+1}", 170, 340), *STEEL), x=ax, y=20, z=900)
            head = s3d.at(s3d.material(s3d.cylinder(f"airpot_head_{i+1}", 164, 42), *PLASTIC), x=ax, y=20, z=1240)
            lever = s3d.at(s3d.material(s3d.box(f"airpot_lever_{i+1}", 36, 90, 38), *lmat), x=ax, y=20, z=1282)
            parts.extend([pot, head, lever])

    # Stepped organizer caddy on right
    caddy_lo = s3d.at(s3d.material(s3d.box("organizer_caddy_base", 360, 320, 120), *PLASTIC), x=360, y=20, z=900)
    caddy_hi = s3d.at(s3d.material(s3d.box("organizer_caddy_top", 360, 160, 120), *PLASTIC), x=360, y=100, z=1020)
    parts.extend([caddy_lo, caddy_hi])

    return s3d.assembly("bodega_coffee_carafe_station", *parts)
