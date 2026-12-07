"""camp_grill_barrel_smoker — 1460x740x1340 mm horizontal offset barrel BBQ smoker.

Angle-iron four-leg cart with two steel wheels and a wire firewood shelf,
hollowed matte-black main drum (l=860, d=480, z=620..1100) with internal chrome
grate and pine prep shelves, left smokestack to z=1340, right offset firebox
(l=420, d=360). Two real hinged lids: joint main_lid_hinge and
firebox_lid_hinge (revolute axis -X, range 0..100 deg), coiled chrome handles.
"""
import sand3d as s3d

BLACK = ("painted_metal", "#2E3236")
STEEL = ("steel", "#4A4F55")
CHROME = ("chrome", "#D9DEE3")
PINE = ("pine", "#D9B77C")
EMBER = ("light", "#FF7A2A")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "main_drum",
    "mass_kg": {"main_drum": 110.0},
    "root_extras": {"propRole": "bbq_smoker", "socketType": "grill", "contactDots": []},
}


def half_shell(name, d_outer, d_inner, length, keep):
    """Horizontal drum shell half, axis along +X from the origin end.

    Local frame: cylinder axis on +Z (0..length), radial x/y. After ry=90 the
    local -X radial maps to world +Z, so 'upper' keeps local x < 0.
    """
    with s3d.facets(16):
        shell = s3d.cylinder(name, d_outer, length)
        bore = s3d.cylinder(name + "_bore", d_inner, length + 40)
    bore = s3d.at(bore, z=-20)
    shell = s3d.cut(shell, bore)
    cutter = s3d.box(name + "_halfcut", d_outer, d_outer + 40, length + 40)
    if keep == "upper":
        cutter = s3d.at(cutter, x=d_outer / 2, z=-20)
    else:
        cutter = s3d.at(cutter, x=-d_outer / 2, z=-20)
    return s3d.cut(shell, cutter)


def build():
    parts = []

    # ---- cart frame: four legs, wheels, wire shelf ----
    for tag, xc, yc in (("fw", -560, -180), ("fe", -20, -180), ("rw", -560, 180), ("re", -20, 180)):
        leg = s3d.box(f"cart_leg_{tag}", 40, 40, 700)
        parts.append(s3d.material(s3d.at(leg, x=xc, y=yc, z=0), *STEEL))
    # two steel wheels on the left legs
    for side, y0 in (("west", 204), ("east", -164)):
        with s3d.facets(12):
            wheel = s3d.cylinder(f"cart_wheel_{side}", 220, 40)
        wheel = s3d.at(wheel, rx=90, x=-600, y=y0, z=110)
        parts.append(s3d.material(wheel, *STEEL))
    # wire firewood shelf between the legs at z=220
    for k in range(5):
        slat = s3d.box(f"shelf_slat_{k}", 30, 360, 14)
        parts.append(s3d.material(s3d.at(slat, x=-560 + k * 130, y=0, z=220), *STEEL))
    for tag, yc in (("front", -170), ("rear", 170)):
        edge = s3d.box(f"shelf_edge_{tag}", 640, 16, 30)
        parts.append(s3d.material(s3d.at(edge, x=-290, y=yc, z=212), *STEEL))

    # ---- main drum: lower shell (fixed) + upper shell lid (hinged) ----
    drum_lo = half_shell("main_drum", 480, 430, 860, "lower")
    drum_lo = s3d.at(drum_lo, ry=90, x=-730, y=0, z=860)
    s3d.material(drum_lo, *BLACK)

    drum_lid = half_shell("main_lid", 480, 430, 860, "upper")
    drum_lid = s3d.at(drum_lid, ry=90, x=-730, y=0, z=864)
    s3d.material(drum_lid, *BLACK)
    with s3d.facets(8):
        coil = s3d.torus("main_lid_handle", 90, 16)
    coil = s3d.at(coil, rx=90, x=-300, y=-150, z=1034)
    s3d.material(coil, *CHROME)
    main_lid_group = s3d.group("main_lid_group", drum_lid, coil)

    # drum end caps
    with s3d.facets(16):
        cap_w = s3d.cylinder("drum_cap_west", 470, 12)
        cap_e = s3d.cylinder("drum_cap_east", 470, 12)
    parts.append(s3d.material(s3d.at(cap_w, ry=90, x=-726, z=860), *BLACK))
    parts.append(s3d.material(s3d.at(cap_e, ry=90, x=114, z=860), *BLACK))

    # internal chrome grill grate
    with s3d.facets(12):
        grate = s3d.cylinder("main_grate", 420, 12)
    parts.append(s3d.material(s3d.at(grate, x=-300, y=0, z=800), *CHROME))

    # front fold-out pine prep shelf and rear tool shelf
    shelf = s3d.box("prep_shelf", 500, 220, 26)
    parts.append(s3d.material(s3d.at(shelf, x=-300, y=-260, z=680), *PINE))
    rear_shelf = s3d.box("rear_tool_shelf", 400, 220, 26)
    parts.append(s3d.material(s3d.at(rear_shelf, x=-300, y=260, z=680), *PINE))
    for tag, xc in (("west", -510), ("east", -90)):
        bracket = s3d.box(f"shelf_bracket_{tag}", 24, 24, 200)
        bracket = s3d.at(bracket, rx=35, x=xc, y=-210, z=560)
        parts.append(s3d.material(bracket, *STEEL))

    # left-end vertical smokestack
    with s3d.facets(12):
        stack = s3d.cylinder("smokestack", 120, 400)
    parts.append(s3d.material(s3d.at(stack, x=-620, y=0, z=900), *BLACK))
    with s3d.facets(12):
        stack_cap = s3d.cone("stack_cap", 150, 40)
    parts.append(s3d.material(s3d.at(stack_cap, x=-620, y=0, z=1300), *BLACK))

    # ---- offset firebox with its own hinged lid ----
    box_lo = half_shell("firebox", 360, 316, 420, "lower")
    box_lo = s3d.at(box_lo, ry=90, x=310, y=0, z=700)
    s3d.material(box_lo, *BLACK)

    box_lid = half_shell("firebox_lid", 360, 316, 420, "upper")
    box_lid = s3d.at(box_lid, ry=90, x=310, y=0, z=704)
    s3d.material(box_lid, *BLACK)
    with s3d.facets(8):
        fcoil = s3d.torus("firebox_handle", 70, 14)
    fcoil = s3d.at(fcoil, rx=90, x=520, y=-100, z=834)
    s3d.material(fcoil, *CHROME)
    firebox_lid_group = s3d.group("firebox_lid_group", box_lid, fcoil)

    # firebox end cap and heat duct joining the main drum
    with s3d.facets(16):
        fcap = s3d.cylinder("firebox_cap", 350, 12)
    parts.append(s3d.material(s3d.at(fcap, ry=90, x=714, z=700), *BLACK))
    duct = s3d.box("firebox_duct", 200, 200, 200)
    parts.append(s3d.material(s3d.at(duct, x=210, y=0, z=660), *BLACK))

    # glowing coal bed inside the firebox
    with s3d.facets(10):
        coals = s3d.cylinder("firebox_coals", 220, 40)
    parts.append(s3d.material(s3d.at(coals, x=520, y=0, z=580), *EMBER))

    # firebox support legs
    for tag, yc in (("front", -120), ("rear", 120)):
        fleg = s3d.box(f"firebox_leg_{tag}", 36, 36, 580)
        parts.append(s3d.material(s3d.at(fleg, x=650, y=yc, z=0), *STEEL))

    # joints: both lids flip open toward the rear (+Y) on -X axes
    s3d.joint("main_lid_hinge", main_lid_group, on=s3d.bbox(drum_lo, "+Y+Z"), axis="-X", range=(0, 100))
    s3d.joint("firebox_lid_hinge", firebox_lid_group, on=s3d.bbox(box_lo, "+Y+Z"), axis="-X", range=(0, 100))

    return s3d.assembly("camp_grill_barrel_smoker", *parts, drum_lo, main_lid_group,
                        box_lo, firebox_lid_group)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_grill_barrel_smoker.glb")
