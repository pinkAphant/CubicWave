"""2600x1400x820 mm stylized low-poly esports victory podium seated at z=0."""
import sand3d as s3d

DARK = ("painted_metal", "#1A1D24")
NEON = ("light", "#FF38B8")
HOLO = ("glass", "#38E8FF")
STEEL = ("brushed_steel", "#2A2E38")


def build():
    parts = []
    # Base plinth (2600 x 1400 x 120)
    plinth = s3d.at(s3d.material(s3d.box("podium_plinth", 2600, 1400, 120), *DARK), z=0)
    parts.append(plinth)

    # Neon underglow strips on front & sides of plinth
    for side, sx in [("left", -1), ("right", 1)]:
        strip = s3d.at(
            s3d.material(s3d.box(f"underglow_{side}", 24, 1280, 24), *NEON),
            x=sx * 1292,
            z=48,
        )
        parts.append(strip)
    front_strip = s3d.at(s3d.material(s3d.box("underglow_front", 2480, 24, 24), *NEON), y=-692, z=48)
    parts.append(front_strip)

    # Three stepped podium blocks (1st center, 2nd left, 3rd right)
    blocks = [
        ("first", 0, 720, 2600 // 3, 520),
        ("second", -880, 480, 2600 // 3, 420),
        ("third", 880, 280, 2600 // 3, 420),
    ]
    for name, bx, h, w, d in blocks:
        blk = s3d.at(
            s3d.material(s3d.box(f"podium_block_{name}", w, d, h), *DARK),
            x=bx,
            y=80,
            z=120,
        )
        parts.append(blk)

    # Front holographic emblem plate on 1st place block
    holo = s3d.at(
        s3d.material(s3d.box("holo_emblem", 420, 24, 240), *HOLO),
        x=0,
        y=-188,
        z=360,
    )
    parts.append(holo)

    return s3d.assembly("ev_podium_esports_victory_stage", *parts)
