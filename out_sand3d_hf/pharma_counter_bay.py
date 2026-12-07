"""Pharmacy prescription drop-off and pickup service counter seated at z=0 (2400x820x1360 mm)."""
import sand3d as s3d

W, D, H = 2400, 820, 1360
WHITE = ("painted_metal", "#EEF2F0")
BIRCH = ("birch", "#D8BE94")
RUBBER = ("rubber", "#23262A")
FROST = ("glass", "#DCECEB", 0.45)
TEAL = ("light", "#2AC4B4")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    kick = s3d.at(s3d.material(s3d.box("rx_kick", 2320, 740, 120), *RUBBER), z=0)
    body = s3d.at(s3d.material(s3d.box("rx_body", 2320, 760, 720), *WHITE), z=120)
    body_cav = s3d.at(s3d.box("rx_body_cav", 620, 520, 420), y=-130, z=300)
    body = s3d.cut(body, body_cav)
    front = s3d.at(s3d.material(s3d.box("rx_birch_front", 2300, 24, 560), *BIRCH), y=-388, z=140)
    top = s3d.at(s3d.material(s3d.box("rx_counter_top", W, D, 60), *BIRCH), z=840)
    parts += [kick, body, front, top]

    # frosted privacy wings (embedded 4mm into counter top)
    for i, x in enumerate((-800, 0, 800)):
        wing = s3d.at(s3d.material(s3d.box("rx_wing_%d" % i, 18, 320, 300), *FROST), x=x, y=-180, z=896)
        parts.append(wing)
    # glowing teal Rx header signboard
    sign = s3d.at(s3d.material(s3d.box("rx_header_sign", 1200, 60, 160), *TEAL), y=-60, z=1200)
    post_l = s3d.at(s3d.material(s3d.cylinder("rx_sign_post_l", 30, 304), *STEEL), x=-560, y=-60, z=900)
    post_r = s3d.at(s3d.material(s3d.cylinder("rx_sign_post_r", 30, 304), *STEEL), x=560, y=-60, z=900)
    parts += [sign, post_l, post_r]

    # clerk-side sliding prescription drawer (protrudes through body front)
    dr_box = s3d.at(s3d.material(s3d.box("rx_drawer", 560, 420, 180), *WHITE), x=-400, y=-180, z=420)
    dr_face = s3d.at(s3d.material(s3d.box("rx_drawer_face", 600, 22, 200), *STEEL), x=-400, y=-393, z=410)
    dr_pull = s3d.at(s3d.material(s3d.box("rx_drawer_pull", 200, 14, 30), *STEEL), x=-400, y=-403, z=500)
    rx_slide = s3d.group("rx_drawer_grp", dr_box, dr_face, dr_pull)
    s3d.joint("rx_drawer_slide", rx_slide, on=s3d.bbox(body, "-Y-Z"), kind="prismatic", axis="Y", range=(0, 340))

    # half-height staff access door hinged at the +X end
    door = s3d.at(s3d.material(s3d.box("rx_staff_door", 16, 480, 560), *BIRCH), x=1170, y=60, z=140)
    handle = s3d.at(s3d.material(s3d.cylinder("rx_staff_handle", 24, 140), *STEEL), x=1180, y=-80, z=440)
    gate = s3d.group("rx_staff_gate_grp", door, handle)
    s3d.joint("staff_swing_gate", gate, on=s3d.bbox(body, "+X-Z"), kind="revolute", axis="Z", range=(-95, 95))
    return s3d.assembly("pharma_counter_bay", *parts, rx_slide, gate)
