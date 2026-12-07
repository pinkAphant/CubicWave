"""Freestanding cast-steel parlor stove with hinged glass firebox door and flue pipe."""
import sand3d as s3d

CONCRETE = ("concrete", "#686B70")
STEEL = ("steel", "#2B2F34")
LEG_STEEL = ("steel", "#26292D")
BARK = ("bark", "#5D402C")
EMBER = ("light", "#FF581A")
GLASS = ("glass", "#D8C7A8")
BRASS = ("brass", "#CFA13E")

W, D, H = 680, 580, 1480


def build():
    parts = []
    # Square concrete hearth pad (680 x 580 x 40 at z=0..40)
    pad = s3d.at(s3d.material(s3d.box("concrete_hearth_pad", 680, 580, 40), *CONCRETE), x=0, y=0, z=0)
    parts.append(pad)

    # Four splayed steel stub legs (z=40..180)
    for idx, (lx, ly, ry, rx) in enumerate((
        (-240, -190, 10, -10), (240, -190, -10, -10),
        (-240, 190, 10, 10), (240, 190, -10, 10),
    )):
        leg = s3d.at(s3d.material(s3d.box(f"stove_stub_leg_{idx+1}", 44, 44, 152), *LEG_STEEL), x=lx, y=ly, z=36, rx=rx, ry=ry)
        parts.append(leg)

    # Firebox body (560 x 480 x 620 at z=180..800, open front -Y)
    fb_bot = s3d.at(s3d.material(s3d.box("firebox_bottom", 560, 480, 40), *STEEL), x=0, y=0, z=180)
    fb_top = s3d.at(s3d.material(s3d.box("firebox_top_plate", 560, 480, 44), *STEEL), x=0, y=0, z=756)
    fb_back = s3d.at(s3d.material(s3d.box("firebox_back_wall", 552, 36, 540), *STEEL), x=0, y=222, z=218)
    fb_l = s3d.at(s3d.material(s3d.box("firebox_left_wall", 36, 444, 540), *STEEL), x=-262, y=-10, z=218)
    fb_r = s3d.at(s3d.material(s3d.box("firebox_right_wall", 36, 444, 540), *STEEL), x=262, y=-10, z=218)
    parts.extend([fb_bot, fb_top, fb_back, fb_l, fb_r])

    # Ember bed + two split bark logs inside fire chamber
    embers = s3d.at(s3d.material(s3d.box("ember_bed", 420, 320, 36), *EMBER), x=0, y=0, z=220)
    parts.append(embers)
    with s3d.facets(8):
        for idx, ly in enumerate((-60, 60)):
            log = s3d.at(s3d.material(s3d.cylinder(f"fire_log_{idx+1}", 96, 360), *BARK), x=-180, y=ly, z=290, ry=90)
            parts.append(log)

    # Vertical 12-facet stovepipe flue collar + stack (d=150, z=800..1480)
    with s3d.facets(12):
        collar = s3d.at(s3d.material(s3d.cylinder("flue_collar", 190, 44), *STEEL), x=0, y=60, z=796)
        stack = s3d.at(s3d.material(s3d.cylinder("stovepipe_stack", 150, 660), *STEEL), x=0, y=60, z=820)
        parts.extend([collar, stack])

    # Front cast-steel door frame with inset heat-glass pane and brass turn latch (`firebox_door`)
    d_l = s3d.at(s3d.material(s3d.box("door_frame_left", 68, 28, 536), *STEEL), x=-236, y=-242, z=220)
    d_r = s3d.at(s3d.material(s3d.box("door_frame_right", 68, 28, 536), *STEEL), x=236, y=-242, z=220)
    d_b = s3d.at(s3d.material(s3d.box("door_frame_bot", 404, 28, 68), *STEEL), x=0, y=-242, z=220)
    d_t = s3d.at(s3d.material(s3d.box("door_frame_top", 404, 28, 68), *STEEL), x=0, y=-242, z=688)
    d_gl = s3d.at(s3d.material(s3d.box("door_heat_glass", 404, 14, 400), *GLASS), x=0, y=-242, z=288)
    latch = s3d.at(s3d.material(s3d.box("brass_turn_latch", 24, 24, 56), *BRASS), x=236, y=-262, z=470)
    door_grp = s3d.group("firebox_door_group", d_l, d_r, d_b, d_t, d_gl, latch)
    parts.append(s3d.joint("firebox_door", door_grp, on=s3d.bbox(fb_l, "-Y"), kind="revolute", axis="-Z", range=(0, 105)))

    return s3d.assembly("fireplace_stove_cast_steel", *parts)
