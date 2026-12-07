"""Heavy cabinet contractor table saw seated at z=0 (1120x860x940 mm)."""
import sand3d as s3d

GREEN = ("painted_metal", "#365C4B")
STEEL = ("brushed_steel", "#B8C0C8")
BLACK = ("painted_metal", "#14161A")
ALU = ("aluminium", "#C6CED4")
GLASS = ("glass", "#E2F2F6")


def build():
    parts = []
    cab = s3d.at(s3d.material(s3d.box("saw_cabinet", 960, 700, 700), *GREEN), z=0)
    cab = s3d.cut(cab, s3d.at(s3d.box("motor_bay", 130, 400, 440), x=420, z=120))
    parts.append(cab)
    # Front bevel handwheel + dust exhaust port (both protrude past y=-350)
    with s3d.facets(12):
        wheel = s3d.material(s3d.torus("bevel_handwheel", 180, 26), *BLACK)
        wheel = s3d.at(wheel, rx=90, x=-260, y=-345, z=300)
    hub = s3d.at(s3d.material(s3d.cylinder("handwheel_hub", 60, 40), *BLACK), rx=90, x=-260, y=-350, z=300)
    dust = s3d.at(s3d.material(s3d.cylinder("dust_port", 120, 80), *BLACK), rx=90, x=140, y=-350, z=180)
    parts += [wheel, hub, dust]
    # Hinged motor access door on the +X face
    door = s3d.at(s3d.material(s3d.box("saw_motor_door", 30, 380, 420), *GREEN), x=460, y=50, z=130)
    dhandle = s3d.at(s3d.material(s3d.cylinder("motor_door_handle", 30, 60), *ALU), ry=90, x=475, y=-120, z=340)
    door = s3d.join(door, dhandle)
    s3d.joint("saw_motor_door", door, on=s3d.bbox(cab, "+X-Z"), kind="revolute", axis="-Z", range=(0, 105))
    parts.append(door)
    # Wide tabletop z=700..740 with twin miter slots
    top = s3d.at(s3d.material(s3d.box("saw_tabletop", 1120, 860, 40), *STEEL), z=700)
    for i, sx in enumerate((-300, 300)):
        top = s3d.cut(top, s3d.at(s3d.box("miter_slot_%d" % i, 18, 760, 40), x=sx, z=700))
    parts.append(top)
    # Circular blade + riving knife + clear guard
    with s3d.facets(16):
        blade = s3d.material(s3d.cylinder("saw_blade", 250, 10), *STEEL)
        blade = s3d.at(blade, rx=90, y=-40, z=745)
    knife = s3d.at(s3d.material(s3d.box("riving_knife", 16, 60, 160), *STEEL), y=10, z=740)
    guard = s3d.at(s3d.material(s3d.box("blade_guard", 300, 140, 70), *GLASS, opacity=0.25), y=-60, z=870)
    parts += [blade, knife, guard]
    # Front/rear steel rails + T-square rip fence (prismatic X)
    rail_f = s3d.at(s3d.material(s3d.cylinder("front_rail", 50, 1120), *STEEL), ry=90, x=-560, y=-400, z=660)
    rail_b = s3d.at(s3d.material(s3d.cylinder("rear_rail", 50, 1120), *STEEL), ry=90, x=-560, y=400, z=660)
    parts += [rail_f, rail_b]
    for i, sx in enumerate((-480, 480)):
        for j, by in enumerate((-380, 380)):
            bracket = s3d.at(s3d.material(s3d.box("rail_bracket_%d_%d" % (i, j), 70, 80, 50), *GREEN), x=sx, y=by, z=640)
            parts.append(bracket)
    fence = s3d.at(s3d.material(s3d.box("rip_fence", 40, 860, 120), *BLACK), x=80, z=740)
    fence_face = s3d.at(s3d.material(s3d.box("rip_fence_face", 16, 860, 90), *ALU), x=52, z=740)
    knob = s3d.at(s3d.material(s3d.cylinder("fence_lock_knob", 80, 50), *BLACK), x=80, y=-300, z=860)
    fence_grp = s3d.group("rip_fence_grp", fence, fence_face, knob)
    s3d.joint("rip_fence_slide", fence_grp, on=s3d.bbox(rail_f, "+Y-Z"), kind="prismatic", axis="X", range=(-320, 320))
    parts.append(fence_grp)
    return s3d.assembly("garage_table_saw", *parts)
