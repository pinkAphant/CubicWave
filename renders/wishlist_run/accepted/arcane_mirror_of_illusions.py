"""Arcane Mirror of Illusions with twin walnut serpents and violet runes."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301E")
GLASS = ("glass", "#B898FF")
RUNE = ("light", "#D888FF")

WIDTH = 780
DEPTH = 360
HEIGHT = 1680


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("mirror_plinth", 780, 360, 80), *WALNUT), z=0)
    parts.append(plinth)

    # Twin twisted walnut serpents framing the mirror
    for side, sx in [("left", -1), ("right", 1)]:
        with s3d.facets(8):
            serpent = s3d.loft(
                f"serpent_{side}",
                s3d.at(s3d.circle(110), x=sx * 280, y=0, z=80),
                s3d.at(s3d.circle(90), x=sx * 240, y=20, z=560),
                s3d.at(s3d.circle(80), x=sx * 310, y=-20, z=1040),
                s3d.at(s3d.circle(70), x=sx * 250, y=0, z=1480),
            )
            parts.append(s3d.material(serpent, *WALNUT))

        head = s3d.at(s3d.material(s3d.box(f"serpent_head_{side}", 120, 120, 100), *WALNUT), x=sx * 250, y=0, z=1480)
        parts.append(head)

    # Tall pointed mirror frame
    frame_outer = s3d.at(s3d.material(s3d.box("mirror_frame", 440, 60, 1360), *WALNUT), y=20, z=120)
    frame_cut = s3d.at(s3d.box("mirror_cut", 340, 80, 1240), y=20, z=180)
    frame = s3d.cut(frame_outer, frame_cut)
    parts.append(frame)

    # Pointed arch crown
    crown = s3d.at(s3d.material(s3d.wedge("mirror_crown", 440, 60, 200, top=0), *WALNUT), y=20, z=1480)
    parts.append(crown)

    # Glowing violet glass mirror pane
    pane = s3d.at(s3d.material(s3d.box("mirror_pane", 340, 24, 1240), *GLASS), y=20, z=180)
    parts.append(pane)

    # Glowing edge runes
    for idx, rz in enumerate([320, 680, 1040, 1320]):
        rune = s3d.at(s3d.material(s3d.box(f"rune_{idx}", 40, 16, 80), *RUNE), x=-190, y=-16, z=rz)
        parts.append(rune)

    return s3d.assembly("arcane_mirror_of_illusions", *parts)
