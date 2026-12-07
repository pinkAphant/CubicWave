"""C12 3000x600x120 mm modular street-edge linear trench drain & granite gutter seated at z=0: dished pale granite `rock` (#8e8a82) border blocks flanking a recessed 240 mm wide galvanized `steel` (#757d86) slotted linear trench grate."""
import sand3d as s3d

W, D, H = 3000, 600, 120
BORDER_W = 120
GRAVE_W = W - 2 * BORDER_W
GRAVE_H = 90
GRAVE_Z = 15
GRAVE_T = 40
GRAVE_C = 160
GRAVE_C2 = 2840
SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#757d86")
ROCK = ("concrete", "#8e8a82")

PIECE_META = {"no_collider": ["c12_grate"]}


def build():
    deck = s3d.material(s3d.box("c12_deck", W, D, H), *SLATE)
    s3d.chamfer(deck, 4, "top side")

    grave_l = s3d.material(
        s3d.at(s3d.box("c12_grave_l", BORDER_W, D, GRAVE_H), x=-(W - BORDER_W) / 2, z=GRAVE_Z),
        *ROCK)
    grave_r = s3d.material(
        s3d.at(s3d.box("c12_grave_r", BORDER_W, D, GRAVE_H), x=+(W - BORDER_W) / 2, z=GRAVE_Z),
        *ROCK)
    grave_l = s3d.chamfer(grave_l, 4, "top side")
    grave_r = s3d.chamfer(grave_r, 4, "top side")

    # recessed 240 mm wide galvanized steel slotted linear trench grate
    grate = s3d.material(
        s3d.at(s3d.box("c12_grate", GRAVE_W, D, GRAVE_T), z=GRAVE_Z + GRAVE_H - GRAVE_T),
        *STEEL)
    s3d.chamfer(grate, 4, "top side")
    slots = [s3d.at(s3d.box("slot", 230, 440, 20), z=GRAVE_Z + GRAVE_H - GRAVE_T - 10)]
    grate = s3d.cut(grate, *slots)

    return s3d.assembly("c12_cobble_gutter_channel_3x1", deck, grave_l, grave_r, grate)
