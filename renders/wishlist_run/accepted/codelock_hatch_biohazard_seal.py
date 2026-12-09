"""Yellow biohazard containment seal door with inflatable gasket and wired glass slit."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D4A624")
DARK_STEEL = ("steel", "#2A2E33")
RUBBER = ("rubber", "#222426")
GLASS = ("glass", "#CDE4EA")
KEYPAD = ("painted_metal", "#1E2024")
LED = ("light", "#FF3B30")

W, D, H = 1350, 360, 2200


def build():
    parts = []
    # Static bulkhead frame (1350 x 360 x 2200)
    frame_l = s3d.at(s3d.material(s3d.box("bulkhead_frame_l", 140, D, H), *DARK_STEEL), x=-605, z=0)
    frame_r = s3d.at(s3d.material(s3d.box("bulkhead_frame_r", 140, D, H), *DARK_STEEL), x=605, z=0)
    frame_top = s3d.at(s3d.material(s3d.box("bulkhead_frame_top", 1070, D, 140), *DARK_STEEL), x=0, z=2060)
    frame_bot = s3d.at(s3d.material(s3d.box("bulkhead_frame_bot", 1070, D, 80), *DARK_STEEL), x=0, z=0)
    parts.extend([frame_l, frame_r, frame_top, frame_bot])

    # Inflatable rubber gasket trim around leaf
    g_top = s3d.at(s3d.material(s3d.box("gasket_top", 1050, 44, 36), *RUBBER), x=0, y=-140, z=2024)
    g_bot = s3d.at(s3d.material(s3d.box("gasket_bot", 1050, 44, 36), *RUBBER), x=0, y=-140, z=80)
    g_l = s3d.at(s3d.material(s3d.box("gasket_l", 36, 44, 1908), *RUBBER), x=-507, y=-140, z=116)
    g_r = s3d.at(s3d.material(s3d.box("gasket_r", 36, 44, 1908), *RUBBER), x=507, y=-140, z=116)
    parts.extend([g_top, g_bot, g_l, g_r])

    # Hinged yellow biohazard door leaf (1000 x 120 x 1900 at z=116..2016)
    leaf_main = s3d.at(s3d.material(s3d.box("bio_door_leaf", 1000, 120, 1900), *YELLOW), x=0, y=-40, z=116)
    slit_glass = s3d.at(s3d.material(s3d.box("observation_slit_glass", 420, 136, 140), *GLASS), x=0, y=-40, z=1480)
    slit_bar_1 = s3d.at(s3d.material(s3d.box("slit_wire_1", 420, 144, 14), *DARK_STEEL), x=0, y=-40, z=1520)
    slit_bar_2 = s3d.at(s3d.material(s3d.box("slit_wire_2", 420, 144, 14), *DARK_STEEL), x=0, y=-40, z=1570)
    keypad = s3d.at(s3d.material(s3d.box("bio_keypad", 140, 44, 220), *KEYPAD), x=340, y=-122, z=1020)
    led = s3d.at(s3d.material(s3d.box("bio_led", 48, 16, 24), *LED), x=340, y=-144, z=1190)
    handle = s3d.at(s3d.material(s3d.box("bio_handle", 40, 40, 240), *DARK_STEEL), x=-380, y=-120, z=920)
    leaf_grp = s3d.group("bio_door_hinge_group", leaf_main, slit_glass, slit_bar_1, slit_bar_2, keypad, led, handle)

    hinge = s3d.joint(
        "bio_door_hinge",
        leaf_grp,
        on=s3d.bbox(frame_l, "+X-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 95),
    )
    parts.append(hinge)

    return s3d.assembly("codelock_hatch_biohazard_seal", *parts)
