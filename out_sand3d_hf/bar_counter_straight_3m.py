"""bar_counter_straight_3m - 3000x950x1100 mm C12 open-back tavern bar counter."""
import sand3d as s3d

W, D, H = 3000, 950, 1100
WALNUT = ("walnut", "#5B3822")
LEATHER = ("leather", "#6E2226")
BRASS = ("brass", "#D4A446")
STEEL = ("brushed_steel", "#C4CCD2")
BLACK = ("painted_metal", "#2C3036")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # polished walnut bartop slab
    top = _b("bartop_slab", W, D, 60, WALNUT, z=1040)
    s3d.chamfer(top, 10, edges="all")
    top = s3d.cut(top, s3d.at(s3d.box("ice_well_slab_cut", 430, 310, 60), x=-900, y=270, z=1040))
    p.append(top)

    # open-back front apron: stiles + recessed wainscoting panels (no closed cabinets)
    p.append(_b("apron_top_rail", W - 40, 60, 80, WALNUT, y=-(D / 2 - 70), z=960))
    p.append(_b("apron_kick_plate", W - 40, 80, 90, WALNUT, y=-(D / 2 - 70), z=0))
    for i, x in enumerate(range(-1350, 1351, 300)):
        p.append(_b(f"wainscot_stile_{i}", 70, 50, 880, WALNUT,
                    x=x, y=-(D / 2 - 70), z=90))
    for i, x in enumerate(range(-1200, 1201, 300)):
        p.append(_b(f"wainscot_recess_{i}", 210, 26, 830, ("walnut", "#4A2C1A"),
                    x=x, y=-(D / 2 - 46), z=130))
    # rear support spine keeps the back explicitly open above and below
    p.append(_b("rear_spine", W - 200, 40, 56, WALNUT, y=(D / 2 - 60), z=984))

    # thick dark-red leather padded elbow bolster along customer top edge
    with s3d.facets(12):
        p.append(s3d.at(s3d.material(
            s3d.cylinder("leather_elbow_bolster", 120, W - 80), *LEATHER),
            y=-(D / 2 - 80), z=1040, ry=90, x=-(W - 80) // 2))
    p.append(_b("bolster_shadow_gap", W - 120, 20, 20, BLACK,
                y=-(D / 2 - 80), z=1028))

    # full-length brass tubular footrail on 4 floor brackets
    with s3d.facets(10):
        p.append(s3d.at(s3d.material(
            s3d.cylinder("brass_footrail", 48, W - 160), *BRASS),
            y=-(D / 2 - 240), z=190, ry=90, x=-(W - 160) // 2))
    for i, x in enumerate((-1300, -450, 450, 1300)):
        p.append(_b(f"footrail_bracket_{i}", 30, 30, 190, BRASS, x=x,
                    y=-(D / 2 - 240), z=0))
        p.append(_b(f"footrail_arm_{i}", 24, 160, 24, BRASS, x=x,
                    y=-(D / 2 - 320), z=190))

    # raised recessed brushed-steel ice-well collar on bartender side
    # recessed ice-well bin mounted under the bartop (no booleans)
    p.append(_b("ice_well_plate", 480, 340, 18, STEEL, x=-900, y=270, z=982))
    p.append(_b("ice_well_wall_f", 500, 30, 60, STEEL, x=-900, y=105, z=980))
    p.append(_b("ice_well_wall_b", 470, 30, 56, STEEL, x=-900, y=435, z=980))
    p.append(_b("ice_well_wall_l", 30, 320, 60, STEEL, x=-1135, y=270, z=980))
    p.append(_b("ice_well_wall_r", 30, 320, 60, STEEL, x=-665, y=270, z=980))
    p.append(_b("ice_glass_fill", 440, 320, 34, ("water", "#DCEBF2"), x=-900, y=270, z=1000))
    for i, x in enumerate((-1300, -450, 450, 1300)):
        p.append(_b(f"footrail_crossbrace_{i}", 40, 170, 30, BRASS, x=x,
                    y=-(D / 2 - 162), z=185))

    # open lower bottle speed shelf on bartender side
    p.append(_b("speed_shelf", W - 300, 260, 30, WALNUT, y=(D / 2 - 220), z=300))
    for i, x in enumerate((-1300, 1300)):
        p.append(_b(f"speed_shelf_post_{i}", 40, 40, 710, WALNUT, x=x,
                    y=(D / 2 - 220), z=330))
    for i, x in enumerate(range(-1150, 1151, 230)):
        with s3d.facets(8):
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"speed_bottle_{i}", 70, 240),
                "glass", ["#7A4A1E", "#2A5A3A", "#5A2A6A"][i % 3]),
                x=x, y=(D / 2 - 220), z=330))
    return s3d.assembly("bar_counter_straight_3m", *p)
