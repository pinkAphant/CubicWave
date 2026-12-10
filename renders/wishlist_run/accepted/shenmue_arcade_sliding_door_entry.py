"""Shenmue PS2-style arcade_retro sliding door entry seated at z=0: faded mustard stucco (#d4a84f) and burgundy trim (#7a2626) real wooden sliding entry door frame with glass panes, threshold step, and hanging noren awning. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MUSTARD = ("concrete", "#D4A84F")
BURGUNDY = ("painted_metal", "#7A2626")
WOOD = ("walnut", "#5E3A20")
GLASS = ("glass", "#9FD4E6")
STEEL = ("steel", "#3A3F45")
LAMP = ("light", "#FFE296")

W, D, H = 1600, 450, 2150


def build():
    parts = []
    # Stucco side piers + lintel
    for sx in (-660, 660):
        parts.append(s3d.at(s3d.material(s3d.box(f"pier_{sx}", 280, D, H), *MUSTARD), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1040, D, 250), *MUSTARD), z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("cornice", 1600, D + 40, 90), *BURGUNDY), z=2060))

    # Burgundy door frame + threshold step
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1040, D, 60), *BURGUNDY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 90, 200, 1840), *BURGUNDY), x=-565, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 90, 200, 1840), *BURGUNDY), x=565, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("head_trim", 1220, 220, 100), *BURGUNDY), z=1900))

    # Sliding wooden door with glass pane (offset to one side)
    dx = -220
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 620, 50, 1820), *WOOD), x=dx, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("door_glass", 420, 60, 700), *GLASS), x=dx, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 40, 80, 200), *STEEL), x=dx + 240, y=-45, z=950))
    parts.append(s3d.at(s3d.material(s3d.box("door_rail", 1040, 60, 50), *STEEL), y=-120, z=1880))

    # Hanging noren awning + lanterns
    parts.append(s3d.at(s3d.material(s3d.box("noren_bar", 1100, 40, 40), *WOOD), y=-240, z=1820))
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"noren_{i}", 300, 20, 320), *BURGUNDY), x=-340 + i * 340, y=-240, z=1500))
    for sx in (-660, 660):
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"lantern_{sx}", 160), *LAMP), x=sx, y=-260, z=1700))

    return s3d.assembly("shenmue_arcade_sliding_door_entry", *parts)
